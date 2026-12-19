// ストーリー定義と実データとの照合。DOM と three.js に依存しない。
export { findEdgesBetween, validateStories } from './engine/stories_lib.js';

export const STORIES = [
  {
    id: 'S1',
    title: '鋼管の椅子',
    title_en: 'The steel-tube chair',
    nodeIds: ['WALTER_GROPIUS', 'MARCEL_BREUER', 'WASSILY_CHAIR'],
    edgeTypes: ['師弟', '制作'],
    text: [
      'グロピウスが創設したバウハウスに、ブロイヤーは学生として入り、やがて家具工房を率いた。',
      'ブロイヤーは自転車のハンドルに着想を得て、曲げた鋼管の椅子ワシリーチェアを生んだ。量産家具の出発点である。',
    ],
    text_en: [
      'Breuer entered the Bauhaus that Gropius had founded as a student, and in time came to lead its furniture workshop.',
      'Inspired by bicycle handlebars, Breuer created the Wassily Chair from bent steel tube — a starting point for mass-produced furniture.',
    ],
    focus: [[0], [1]],
  },
  {
    id: 'S2',
    title: 'アアルトの曲木',
    title_en: "Aalto's bentwood",
    nodeIds: ['ALVAR_AALTO', 'L_LEG', 'STOOL_60'],
    edgeTypes: ['発明', '可能にした'],
    text: [
      'アアルトは、木の脚を直角に曲げて天板に直接留める L レッグを考案した。',
      'L レッグはスツール60を可能にし、部品の標準化と量産への道を開いた。',
    ],
    text_en: [
      'Aalto devised the L-leg, bending a wooden leg at a right angle so it could be fastened directly to a top.',
      'The L-leg made Stool 60 possible, opening the way to standardized parts and mass production.',
    ],
    focus: [[0], [1]],
  },
  {
    id: 'S3',
    title: 'ペリアンから柳宗理へ',
    title_en: 'From Perriand to Yanagi',
    nodeIds: ['CHARLOTTE_PERRIAND', 'SORI_YANAGI', 'BUTTERFLY_STOOL'],
    edgeTypes: ['師弟', '制作'],
    text: [
      '来日したペリアンの通訳と助手を務めた柳宗理は、近代デザインの方法を間近で学んだ。',
      '柳は成形合板を蝶の羽のように組んだバタフライスツールを発表し、日本の戦後デザインの象徴になった。',
    ],
    text_en: [
      'Yanagi Sori, who served as interpreter and assistant to Perriand during her stay in Japan, learned the methods of modern design at close hand.',
      'Yanagi presented the Butterfly Stool, its molded plywood joined like the wings of a butterfly — an emblem of postwar Japanese design.',
    ],
    focus: [[0], [1]],
  },
];
