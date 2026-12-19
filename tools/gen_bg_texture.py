"""デザインと人の関連地図の背景テクスチャ（BACKGROUND_TEXTURE 用）を生成する。種固定で決定的。

テーマ「鋼と合板とプラスチック」:
- 鋼: 水平方向の細いブラッシュドライン（冷たいグレー、低コントラスト）
- 合板: 横方向にゆっくりうねる木目の帯（暖かいタンの色移り）
- プラスチック: 3分野色（家具 #e9a13b／プロダクト #9fb4c7／グラフィック #ef6461）の
  小さな点をごくまばらに散らす

継ぎ目なしの作り: すべての模様を「整数波数の正弦波の重ね合わせ」で作る。
周期がタイル寸法の約数に一致するため、左右・上下の端がそのまま循環する。
点も端を回り込ませて打つ（±S ずらした複製にも描く）。

明度についての注意（過去の教訓）: この画像は config.js の opacity 0.15 で
暗い地色の上に重なる。画像自体を暗く作ると 0.15 倍との二重減衰で知覚できなく
なるため、「暗い色味」を保ちつつ明度は中位（平均 ~100）に置き、模様の振幅も
確保する。地の色味は鋼の冷たいグレーと合板の暖かいタンの中間にする。

usage: python3 tools/gen_bg_texture.py [出力先]   既定は repo ルートの bg_texture.png
"""
import sys

import numpy as np
from PIL import Image

S = 512
out = sys.argv[1] if len(sys.argv) > 1 else 'bg_texture.png'
rng = np.random.default_rng(20261219)

yy, xx = np.mgrid[0:S, 0:S].astype(np.float64)


def pfield(specs, seed):
    """整数波数 (mx, my) の正弦波の重ね合わせ。平均0・標準偏差1に正規化。

    specs: (mx の候補, my の候補, 成分数) 。波数が整数なのでタイル端で循環する。
    最大値ではなく標準偏差で割るのは、ピーク基準だと実効の振幅（RMS）が
    成分数に埋もれて小さくなり、opacity で重ねたときに知覚できなくなるため。
    """
    r = np.random.default_rng(seed)
    acc = np.zeros((S, S))
    mx_c, my_c, n = specs
    for _ in range(n):
        mx = int(r.choice(mx_c))
        my = int(r.choice(my_c))
        if mx == 0 and my == 0:
            continue
        amp = r.uniform(0.4, 1.0)
        ph = r.uniform(0, 2 * np.pi)
        acc += amp * np.sin(2 * np.pi * (mx * xx + my * yy) / S + ph)
    sd = acc.std() or 1.0
    return acc / sd


# --- 地: 鋼の冷たさと合板の暖かさの中間のグレージュ ---
base = np.zeros((S, S, 3))
base[..., 0] = 104.0
base[..., 1] = 100.0
base[..., 2] = 94.0

# 広いうねり（明度、弱く）
broad = pfield(([0, 1, 2], [1, 2, 3], 10), seed=11) * 10.0

# 鋼: 細い水平ブラッシュドライン。行プロファイル（y 方向だけの模様）を
# 円形たたみ込み相当の FFT 平滑で作る。円形平滑は全行を対称に扱うため、
# 継ぎ目の段差だけが大きくなることがない（正弦波の重ね合わせだと mx=0 の
# 模様は継ぎ目で位相が1点に固定され、段差が平均より大きく出る）。
def row_profile(seed):
    r = np.random.default_rng(seed)
    w = r.standard_normal(S)
    F = np.fft.rfft(w)
    freqs = np.fft.rfftfreq(S)  # cycles / sample
    def gauss(sigma_rows):
        return np.exp(-2 * (np.pi * freqs * sigma_rows) ** 2)
    prof = np.fft.irfft(F * (0.75 * gauss(0.7) + 0.45 * gauss(2.2)), n=S)
    prof = prof / (prof.std() or 1.0)
    return np.repeat(prof[:, None], S, axis=1)


steel = row_profile(23)
steel_lum = steel * 17.0
steel_cool = steel * 6.0  # 正のところで B を上げ R を下げる

# 合板: ゆっくりうねる横帯で暖かいタンへ色を移す + 細かい木目の筋。
ply_warm = pfield(([0, 1, 2], [2, 3, 4, 5, 6, 7], 12), seed=37)  # 標準偏差1
ply_grain = pfield(([0, 1, 2, 3], list(range(16, 45)), 26), seed=41) * 7.0

lum = broad + steel_lum + ply_grain
R = base[..., 0] + lum + ply_warm * 16.0 - steel_cool
G = base[..., 1] + lum + ply_warm * 5.0
B = base[..., 2] + lum - ply_warm * 12.0 + steel_cool
img = np.dstack([R, G, B])

# --- プラスチック: 3分野色の小さな点をまばらに（端は回り込み） ---
FIELD_COLORS = [(233, 161, 59), (159, 180, 199), (239, 100, 97)]  # 家具/プロダクト/グラフィック
n_dots = 84
for _ in range(n_dots):
    cx = float(rng.uniform(0, S))
    cy = float(rng.uniform(0, S))
    rad = float(rng.choice([1.2, 1.8, 2.6], p=[0.5, 0.35, 0.15]))
    col = np.array(FIELD_COLORS[int(rng.integers(0, 3))], dtype=np.float64)
    alpha = 0.55
    x0, x1 = int(cx - rad * 2), int(cx + rad * 2) + 1
    y0, y1 = int(cy - rad * 2), int(cy + rad * 2) + 1
    for oy in (-S, 0, S):
        for ox in (-S, 0, S):
            for py in range(y0, y1):
                for px in range(x0, x1):
                    d2 = (px - cx) ** 2 + (py - cy) ** 2
                    if d2 > (rad * 1.6) ** 2:
                        continue
                    w = alpha * max(0.0, 1.0 - np.sqrt(d2) / (rad * 1.6))
                    iy, ix = (py + oy) % S, (px + ox) % S
                    img[iy, ix] = img[iy, ix] * (1 - w) + col * w

img = np.clip(img, 0, 255).astype(np.uint8)
Image.fromarray(img, 'RGB').save(out)
lum_out = img.mean(axis=2)
print(f'wrote {out}: {S}x{S}, mean RGB {img.reshape(-1, 3).mean(axis=0).round(1)}, '
      f'lum mean {lum_out.mean():.1f} std {lum_out.std():.1f}')
