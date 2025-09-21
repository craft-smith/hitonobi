import html2canvas from 'html2canvas';
import pdfMake from 'pdfmake/build/pdfmake';

// 72dpi 時の mm => px 換算比
// 計算式は 1/(25.4mm / 72dpi)
const RATE = 2.83464566929;

// A3 297mm x 419mm
//const PAGE_WIDTH = 297 * RATE;
//const PAGE_HEIGHT = 419 * RATE;

// TODO: 仮置き。後でページ設計に合わせて修正
//const CONTENT_WIDTH = 297 * RATE;
//const CONTENT_HEIGHT = 419 * RATE;
//const PAGE_MARGINS = [0 * RATE, 0 * RATE];

// A4 210mm x 297mm
//const PAGE_WIDTH = 210 * RATE;
//const PAGE_HEIGHT = 297 * RATE;

// TODO: 仮置き。後でページ設計に合わせて修正
//const CONTENT_WIDTH = 210 * RATE;
//const CONTENT_HEIGHT = 297 * RATE;
const PAGE_MARGINS = [0 * RATE, 0 * RATE];

/* for ts
interface PdfProps {
  dataUrl: string;
  pageSize?: {
    width: number;
    height: number;
  };
  pageOrientation?: string;
  contentSize?: {
    width: number;
    height: number;
  };
  pageMargins?: [number, number];
}
*/

/**
 * HTMLからPDFを生成
 * @param {HTMLElement} element
 */
export async function createPdfFromHtml(element) {
  const pdfProps = await createPdfProps(element);
  createPdf(pdfProps);
}

/**
 * PDF出力用のPdfPropsを作成
 * @param {HTMLElement} element
 * @param {boolean} isOnlyQrCode
 * @returns {Promise<PdfProps>}
 */
async function createPdfProps(element) {
  // html2canvas実行
  const options = {
    // HACK: ブラウザ依存でcanvasサイズが変わらないように、scaleは固定値。IEでのぼやけ対策で十分大きめの2にした
    scale: 2,
  };
  const canvas = await html2canvas(element, options);

  const dataUrl = canvas.toDataURL();
  const pageWidth = canvas.width;
  const pageHeight = canvas.height;

  const pdfProps = {
    dataUrl,
    pageSize: {
      width: pageWidth,
      height: pageHeight,
    },
    pageOrientation: 'PORTRAIT',
    contentSize: {
      width: pageWidth,
      height: pageHeight,
    },
    pageMargins: PAGE_MARGINS,
  };

  return pdfProps;
}

/**
 * エンコードされた画像URLを貼り付けたPDFを出力する
 * @param {PdfProps} pdfProps
 */
function createPdf(pdfProps) {
  const { dataUrl, contentSize, pageMargins } = pdfProps;
  // tsエラー回避のため一時的にany
  const pageSize = pdfProps.pageSize;
  const pageOrientation = pdfProps.pageOrientation;

  const documentDefinitions = {
    pageSize,
    pageOrientation,
    content: {
      image: dataUrl,
      ...contentSize,
    },
    pageMargins,
  };

  // ファイル名生成
  const date = new Date();
  const Y = date.getFullYear();
  const M = ('00' + (date.getMonth() + 1)).slice(-2);
  const D = ('00' + date.getDate()).slice(-2);
  const h = ('00' + date.getHours()).slice(-2);
  const m = ('00' + date.getMinutes()).slice(-2);
  const s = ('00' + date.getSeconds()).slice(-2);

  const fileName = 'Hitonobi_' + Y + M + D + h + m + s;

  // PDFダウンロード
  pdfMake.createPdf(documentDefinitions).download(fileName);
}
