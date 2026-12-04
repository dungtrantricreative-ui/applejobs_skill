import { clamp, lerp, phase, spring } from './motion.js';

export const WIDTH = 720;
export const HEIGHT = 1280;
export const DURATION = 12;

const C = {
  paper: '#F2EEE5',
  ink: '#24231F',
  muted: '#777267',
  vermilion: '#C94B35',
  olive: '#697A5B',
  line: '#D2CBBE',
  pale: '#E6DFD1',
};

function text(ctx, value, x, y, font, color = C.ink, align = 'left') {
  ctx.save();
  ctx.font = font;
  ctx.fillStyle = color;
  ctx.textAlign = align;
  ctx.textBaseline = 'alphabetic';
  ctx.fillText(value, x, y);
  ctx.restore();
}

function line(ctx, x1, y1, x2, y2, color, width = 2) {
  ctx.save();
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
  ctx.restore();
}

function drawBase(ctx) {
  ctx.fillStyle = C.paper;
  ctx.fillRect(0, 0, WIDTH, HEIGHT);
}

function sceneOne(ctx, t) {
  drawBase(ctx);
  const words = [
    { value: 'Đừng chuyển', y: 412 },
    { value: 'động chỉ', y: 520 },
    { value: 'để đẹp.', y: 628 },
  ];
  words.forEach((item, index) => {
    const p = spring(t, 0.28 + index * 0.18, { stiffness: 155, damping: 19 });
    ctx.save();
    ctx.globalAlpha = clamp(p);
    ctx.translate(0, lerp(34, 0, p));
    text(ctx, item.value, 54, item.y, '700 77px Georgia, "Times New Roman", serif', C.ink);
    ctx.restore();
  });
  const rule = phase(t, 1.0, 0.7);
  ctx.fillStyle = C.vermilion;
  ctx.fillRect(56, 688, 420 * rule, 8);
  const note = phase(t, 1.45, 0.45);
  ctx.save();
  ctx.globalAlpha = note;
  text(ctx, 'MỖI CHUYỂN ĐỘNG CẦN MỘT LÝ DO.', 56, 760, '600 18px Arial, sans-serif', C.vermilion);
  ctx.restore();
  text(ctx, 'Ý tưởng đi trước hiệu ứng.', 56, 1000, 'italic 29px Georgia, "Times New Roman", serif', C.muted);
  ctx.fillStyle = C.vermilion;
  ctx.fillRect(560, 912, 102, 102);
  ctx.fillStyle = C.paper;
  ctx.fillRect(580, 932, 62, 62);
  ctx.fillStyle = C.vermilion;
  ctx.fillRect(598, 950, 26, 26);
}

function sceneTwo(ctx, t) {
  drawBase(ctx);
  text(ctx, 'Cho người xem', 56, 360, '700 49px Georgia, "Times New Roman", serif');
  text(ctx, 'biết nhìn vào đâu.', 56, 426, '700 49px Georgia, "Times New Roman", serif');

  const reveal = phase(t, 0.55, 1.25);
  const pathEnd = lerp(80, 565, reveal);
  line(ctx, 82, 650, pathEnd, 650, C.ink, 3);
  ctx.fillStyle = C.vermilion;
  ctx.beginPath();
  ctx.arc(pathEnd, 650, 14, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = C.paper;
  ctx.beginPath();
  ctx.arc(pathEnd, 650, 5, 0, Math.PI * 2);
  ctx.fill();

  const card = phase(t, 1.1, 0.65);
  ctx.save();
  ctx.globalAlpha = card;
  ctx.translate(0, lerp(34, 0, card));
  ctx.fillStyle = C.pale;
  ctx.fillRect(82, 742, 552, 188);
  ctx.fillStyle = C.vermilion;
  ctx.fillRect(82, 742, 8, 188);
  text(ctx, 'HƯỚNG NHÌN', 116, 800, '600 15px Arial, sans-serif', C.muted);
  text(ctx, 'Từ câu hỏi', 116, 862, '700 35px Georgia, "Times New Roman", serif');
  text(ctx, 'đến bằng chứng.', 116, 908, '700 35px Georgia, "Times New Roman", serif');
  ctx.restore();
  text(ctx, 'Một đường nối — một quan hệ.', 56, 1050, 'italic 25px Georgia, "Times New Roman", serif', C.muted);
}

function sceneThree(ctx, t) {
  drawBase(ctx);
  text(ctx, 'Một ý chính.', 56, 360, '700 54px Georgia, "Times New Roman", serif');
  text(ctx, 'Một thứ tự đọc.', 56, 426, '700 54px Georgia, "Times New Roman", serif');
  text(ctx, 'THỨ TỰ NHẤN', 56, 548, '600 15px Arial, sans-serif', C.muted);

  const bars = [
    { y: 606, w: 492, label: 'CHÍNH', color: C.vermilion, at: 0.35 },
    { y: 704, w: 360, label: 'PHỤ', color: C.olive, at: 0.72 },
    { y: 802, w: 222, label: 'GHI CHÚ', color: C.muted, at: 1.08 },
  ];
  bars.forEach((bar) => {
    const p = phase(t, bar.at, 0.55);
    ctx.fillStyle = C.line;
    ctx.fillRect(56, bar.y, 540, 45);
    ctx.fillStyle = bar.color;
    ctx.fillRect(56, bar.y, bar.w * p, 45);
    text(ctx, bar.label, 56, bar.y + 72, '600 14px Arial, sans-serif', C.ink);
  });
  text(ctx, 'Không phải mọi thứ đều cần nổi bật.', 56, 1036, 'italic 25px Georgia, "Times New Roman", serif', C.muted);
}

function sceneFour(ctx, t) {
  drawBase(ctx);
  const steps = [
    { label: 'Ý TƯỞNG', y: 412, color: C.vermilion },
    { label: 'BỐ CỤC', y: 622, color: C.olive },
    { label: 'CHUYỂN ĐỘNG', y: 832, color: C.ink },
  ];
  steps.forEach((step, index) => {
    const p = spring(t, 0.25 + index * 0.42, { stiffness: 145, damping: 21 });
    ctx.save();
    ctx.globalAlpha = clamp(p);
    ctx.translate(lerp(-38, 0, p), 0);
    ctx.fillStyle = step.color;
    ctx.beginPath();
    ctx.arc(78, step.y - 16, 11, 0, Math.PI * 2);
    ctx.fill();
    text(ctx, step.label, 112, step.y, '700 42px Georgia, "Times New Roman", serif');
    ctx.restore();
    if (index < steps.length - 1) {
      const arrowP = phase(t, 0.8 + index * 0.42, 0.5);
      line(ctx, 78, step.y + 2, 78, step.y + 116 * arrowP, C.line, 3);
    }
  });
  const end = phase(t, 1.45, 0.5);
  ctx.save();
  ctx.globalAlpha = end;
  text(ctx, 'Tạo dấu ấn riêng.', 56, 1070, 'italic 30px Georgia, "Times New Roman", serif', C.vermilion);
  ctx.restore();
}

const scenes = [sceneOne, sceneTwo, sceneThree, sceneFour];
const sceneStarts = [0, 2.4, 5.7, 8.5];

export function renderAt(ctx, seconds) {
  const t = clamp(seconds, 0, DURATION - 1 / 30);
  let index = sceneStarts.findIndex((start, i) => t >= start && (i === sceneStarts.length - 1 || t < sceneStarts[i + 1]));
  if (index < 0) index = scenes.length - 1;
  scenes[index](ctx, t - sceneStarts[index]);
}
