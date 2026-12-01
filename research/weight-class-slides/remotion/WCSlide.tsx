// Weight Class slideshow slides (1080x1440 stills), one layout per viral format we mirrored.
// Rendered with renderStill (see scripts in LeadFinder research/weight-class-slides/render_slides.mjs).
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

const F = (f: string) => staticFile(`wc/fonts/${f}`);
const P = (k: string) => staticFile(`wc/photos/${k}.jpg`);
const A = (f: string) => staticFile(`wc/app/${f}`);
const FONTS = `
@font-face{font-family:Mont;font-weight:500;src:url(${F("montserrat-latin-500-normal.woff")})}
@font-face{font-family:Mont;font-weight:600;src:url(${F("montserrat-latin-600-normal.woff")})}
@font-face{font-family:Serif;font-weight:500;src:url(${F("playfair-display-latin-500-normal.woff")})}
@font-face{font-family:Serif;font-style:italic;font-weight:500;src:url(${F("playfair-display-latin-500-italic.woff")})}
@font-face{font-family:Cond;font-weight:600;src:url(${F("oswald-latin-600-normal.woff")})}`;
// TikTok-style white text with a soft shadow
const tt: React.CSSProperties = { fontFamily: "Mont", fontWeight: 600, color: "#fff", textShadow: "0 2px 10px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.6)" };
const cover = (k: string, style: React.CSSProperties = {}) => <Img src={P(k)} style={{ width: "100%", height: "100%", objectFit: "cover", ...style }} />;

export type Slide = Record<string, any> & { layout: string };

const Split = ({ s }: { s: Slide }) => (
  <AbsoluteFill>
    {[s.top, s.bottom].map((h: any, i: number) => (
      <div key={i} style={{ position: "absolute", left: 0, right: 0, top: i * 720, height: 720, overflow: "hidden" }}>
        {cover(h.photo)}
        <div style={{ ...tt, position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 50 }}>{h.label}</div>
      </div>
    ))}
  </AbsoluteFill>
);

const Grid2 = ({ s }: { s: Slide }) => (
  <AbsoluteFill>
    {s.photos.map((k: string, i: number) => (
      <div key={i} style={{ position: "absolute", left: (i % 2) * 540, top: Math.floor(i / 2) * 720, width: 540, height: 720, overflow: "hidden" }}>{cover(k)}</div>
    ))}
    <div style={{ ...tt, position: "absolute", left: 0, right: 0, top: 690, textAlign: "center", fontSize: 52 }}>{s.caption}</div>
  </AbsoluteFill>
);

const BigText = ({ s }: { s: Slide }) => (
  <AbsoluteFill>
    {cover(s.photo, { filter: s.dim ? "brightness(.78)" : undefined })}{s.texts && <div style={{ position: "absolute", inset: 0, background: "linear-gradient(rgba(0,0,0,.45), rgba(0,0,0,0) 30%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55))" }} />}
    {(s.texts || []).map((t: any, i: number) => (
      <div key={i} style={{ position: "absolute", left: 60, right: 60, top: t.top, textAlign: t.align || "center", fontFamily: t.font === "serif" ? "Serif" : "Mont", fontWeight: 600,
        fontSize: t.size || 84, lineHeight: 1.05, color: t.color || "#fff", textShadow: "0 3px 14px rgba(0,0,0,.5)", whiteSpace: "pre-line" }}>{t.text}</div>
    ))}
    {s.box && <div style={{ position: "absolute", left: 140, right: 140, top: s.box.top, background: "#fff", padding: "34px 30px", textAlign: "center", fontFamily: "Serif", fontSize: 56, lineHeight: 1.15, color: "#111" }}>{s.box.text}</div>}
  </AbsoluteFill>
);

const ListGrid = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#fff", alignItems: "center" }}>
    <div style={{ marginTop: 90, fontFamily: "Serif", fontSize: 72, letterSpacing: 2, color: "#111" }}>{s.title}</div>
    {s.sub && <div style={{ marginTop: 6, fontFamily: "Mont", fontSize: 30, color: "#666" }}>{s.sub}</div>}
    <div style={{ marginTop: 44, display: "grid", gridTemplateColumns: "repeat(3, 250px)", gap: "26px 46px" }}>
      {s.items.map((it: any, i: number) => (
        <div key={i} style={{ textAlign: "center" }}>
          <div style={{ width: 250, height: 250, borderRadius: 26, overflow: "hidden" }}>{cover(it.photo)}</div>
          <div style={{ marginTop: 14, fontFamily: "Serif", fontSize: 36, color: "#111", lineHeight: 1.1 }}>{it.label}</div>
          {it.note && <div style={{ fontFamily: "Mont", fontSize: 24, color: "#777", marginTop: 4 }}>{it.note}</div>}
        </div>
      ))}
    </div>
    {s.foot && <div style={{ position: "absolute", bottom: 34, fontFamily: "Mont", fontSize: 24, color: "#888" }}>{s.foot}</div>}
  </AbsoluteFill>
);

const Pill = ({ t }: { t: string }) => <span style={{ background: "#FFE27A", borderRadius: 14, padding: "8px 22px", fontFamily: "Mont", fontWeight: 600, fontSize: 40, color: "#111" }}>{t}</span>;
const Compare = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#FBF8F1", alignItems: "center" }}>
    <div style={{ position: "absolute", left: -120, top: -120, width: 380, height: 380, borderRadius: "50%", background: "#FFE9A8" }} />
    <div style={{ position: "absolute", right: -140, bottom: -140, width: 420, height: 420, borderRadius: "50%", background: "#FFE9A8" }} />
    <div style={{ position: "relative", zIndex: 2, marginTop: 120, fontFamily: "Mont", fontWeight: 600, fontSize: 66, textAlign: "center", lineHeight: 1.1, color: "#111", whiteSpace: "pre-line" }}>{s.title}</div>
    <div style={{ position: "relative", zIndex: 2, marginTop: 90, display: "flex", gap: 120, alignItems: "flex-start" }}>
      {[s.left, s.right].map((c: any, i: number) => (
        <div key={i} style={{ width: 380, textAlign: "center" }}>
          <div style={{ width: 380, height: 380, borderRadius: "50%", overflow: "hidden", boxShadow: "0 18px 40px rgba(0,0,0,.18)" }}>{cover(c.photo)}</div>
          <div style={{ marginTop: 36, fontFamily: "Mont", fontWeight: 600, fontSize: 36, color: "#111" }}>{c.name}</div>
          <div style={{ marginTop: 22 }}><Pill t={c.kcal} /></div>
          <div style={{ marginTop: 22, fontFamily: "Mont", fontSize: 28, color: "#444", lineHeight: 1.4, whiteSpace: "pre-line" }}>{c.detail}</div>
        </div>
      ))}
    </div>
    <div style={{ position: "absolute", top: 560, fontSize: 80, color: "#111", fontFamily: "Mont" }}>→</div>
    <Footer />
  </AbsoluteFill>
);
const Footer = ({ dark }: { dark?: boolean }) => (
  <div style={{ position: "absolute", bottom: 54, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 14 }}>
    <Img src={A("icon.png")} style={{ width: 44, height: 44, borderRadius: 11 }} />
    <span style={{ fontFamily: "Mont", fontWeight: 600, fontSize: 30, color: dark ? "#fff" : "#111" }}>Weight Class</span>
    <span style={{ fontFamily: "Mont", fontSize: 22, color: dark ? "#ddd" : "#888" }}>· numbers from USDA FoodData Central</span>
  </div>
);

const Plate = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#E9E5DF", alignItems: "center" }}>
    <div style={{ marginTop: 150, background: "#fff", borderRadius: 18, padding: "10px 34px", fontFamily: "Mont", fontWeight: 600, fontSize: 64, color: "#111" }}>{s.name}</div>
    <div style={{ marginTop: 14, background: "#fff", borderRadius: 10, padding: "6px 22px", fontFamily: "Mont", fontWeight: 600, fontSize: 38, color: "#111" }}>{s.amount}</div>
    <div style={{ marginTop: 70, width: 860, height: 860, borderRadius: "50%", background: "#fff", boxShadow: "0 20px 50px rgba(0,0,0,.12)", display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div style={{ width: 760, height: 760, borderRadius: "50%", overflow: "hidden" }}>{cover(s.photo)}</div>
    </div>
  </AbsoluteFill>
);

const PhoneCTA = ({ s }: { s: Slide }) => (
  <AbsoluteFill>
    {cover(s.photo, { filter: "brightness(.55) blur(2px)", transform: "scale(1.05)" })}
    <div style={{ ...tt, position: "absolute", left: 70, right: 70, top: 110, fontSize: 64, lineHeight: 1.1, textAlign: "center", whiteSpace: "pre-line" }}>{s.headline}</div>
    <Img src={A(s.screen)} style={{ position: "absolute", left: 260, top: 300, width: 560, borderRadius: 40, boxShadow: "0 30px 60px rgba(0,0,0,.45)" }} />
    <div style={{ ...tt, position: "absolute", left: 0, right: 0, bottom: 80, fontSize: 46, textAlign: "center" }}>{s.cta}</div>
  </AbsoluteFill>
);

const PhotoOnly = ({ s }: { s: Slide }) => <AbsoluteFill>{cover(s.photo)}</AbsoluteFill>;

const OldNew = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#fff" }}>
    {s.title && <div style={{ position: "absolute", top: 70, left: 0, right: 0, textAlign: "center", fontFamily: "Mont", fontSize: 30, color: "#888" }}>{s.title}</div>}
    {[s.old, s.new].map((c: any, i: number) => (
      <div key={i} style={{ position: "absolute", top: 180, left: 60 + i * 500, width: 460, textAlign: "center" }}>
        <div style={{ fontFamily: "Mont", fontWeight: i ? 600 : 500, fontSize: 70, color: "#111" }}>{i ? "NEW ME" : "OLD ME"}</div>
        <div style={{ margin: "56px auto 0", width: 440, height: 520, borderRadius: 24, overflow: "hidden", background: "#111" }}>{c.app ? <Img src={A(c.app)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "top" }} /> : cover(c.photo)}</div>
        <div style={{ marginTop: 48, fontFamily: "Mont", fontSize: 40, lineHeight: 1.35, color: "#222", textAlign: "left", whiteSpace: "pre-line" }}>{"✓ " + c.text}</div>
      </div>
    ))}
    <div style={{ position: "absolute", top: 200, bottom: 160, left: 539, width: 2, background: "#e5e5e5" }} />
    {s.source && <div style={{ position: "absolute", bottom: 60, left: 0, right: 0, textAlign: "center", fontFamily: "Mont", fontSize: 22, color: "#999" }}>{s.source}</div>}
  </AbsoluteFill>
);

const QuizHook = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#BFE3F5", alignItems: "center", justifyContent: "center" }}>
    <div style={{ width: 860, padding: "90px 60px", background: "repeating-linear-gradient(#fff 0 64px, #cfe3ef 64px 66px)", borderRadius: 18, boxShadow: "0 18px 40px rgba(0,0,0,.12)", textAlign: "center",
      fontFamily: "Mont", fontWeight: 600, fontSize: 80, lineHeight: 1.18, color: "#111", whiteSpace: "pre-line" }}>{s.text}</div>
  </AbsoluteFill>
);
const QuizPhoto = ({ s }: { s: Slide }) => (
  <AbsoluteFill>{cover(s.photo)}<div style={{ ...tt, position: "absolute", left: 60, right: 60, top: 170, textAlign: "center", fontSize: 60, whiteSpace: "pre-line" }}>{s.text}</div></AbsoluteFill>
);
// The Weight Class result card, drawn in the app's own style (see App Store screenshot "Snap a meal. Get the numbers.")
const Answer = ({ s }: { s: Slide }) => (
  <AbsoluteFill>
    {cover(s.photo, { filter: "brightness(.5) blur(3px)", transform: "scale(1.06)" })}
    <div style={{ position: "absolute", left: 80, right: 80, top: 260, background: "#fff", borderRadius: 48, padding: "56px 54px", boxShadow: "0 30px 70px rgba(0,0,0,.35)" }}>
      <div style={{ fontFamily: "Mont", fontWeight: 600, fontSize: 54, color: "#111", lineHeight: 1.1 }}>{s.meal}</div>
      <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 26 }}>
        <span style={{ fontSize: 70 }}>🔥</span><span style={{ fontFamily: "Mont", fontWeight: 600, fontSize: 130, color: "#111" }}>{s.kcal}</span>
        <span style={{ fontFamily: "Mont", fontSize: 40, color: "#888" }}>calories</span>
      </div>
      <div style={{ display: "flex", gap: 22, marginTop: 30 }}>
        {[["Protein", s.p, "#E8505B"], ["Carbs", s.c, "#F0A030"], ["Fats", s.f, "#3E7BE8"]].map(([n, v, col]: any) => (
          <div key={n} style={{ flex: 1, border: "2px solid #eee", borderRadius: 26, padding: "22px 24px" }}>
            <div style={{ fontFamily: "Mont", fontSize: 30, color: "#333" }}><span style={{ color: col }}>●</span> {n}</div>
            <div style={{ fontFamily: "Mont", fontWeight: 600, fontSize: 62, color: col, marginTop: 6 }}>{v}<span style={{ fontSize: 38 }}>g</span></div>
          </div>
        ))}
      </div>
      <div style={{ marginTop: 30, fontFamily: "Mont", fontSize: 27, color: "#666", lineHeight: 1.4, whiteSpace: "pre-line" }}>{s.counted}</div>
    </div>
    {s.note && <div style={{ ...tt, position: "absolute", left: 70, right: 70, bottom: 110, textAlign: "center", fontSize: 40, whiteSpace: "pre-line" }}>{s.note}</div>}
  </AbsoluteFill>
);

const Cheat = ({ s }: { s: Slide }) => (
  <AbsoluteFill style={{ background: "#F7F6F0", alignItems: "center" }}>
    <div style={{ marginTop: 70, fontFamily: "Mont", fontWeight: 600, fontSize: 28, letterSpacing: 3, color: "#3F6B2F" }}>{s.kicker}</div>
    <div style={{ fontFamily: "Cond", fontSize: s.big ? 150 : 112, lineHeight: 0.98, color: "#111", textAlign: "center", whiteSpace: "pre-line", marginTop: 8 }}>{s.title}</div>
    {s.sub && <div style={{ marginTop: 14, fontFamily: "Mont", fontWeight: 600, fontSize: 30, color: "#3F6B2F", letterSpacing: 1 }}>{s.sub}</div>}
    {s.items && <div style={{ marginTop: 36, display: "grid", gridTemplateColumns: `repeat(${s.cols || 2}, ${s.cols === 4 ? 210 : 220}px)`, gap: s.cols === 4 ? "26px 26px" : "22px 150px" }}>
      {s.items.map((it: any, i: number) => (
        <div key={i} style={{ textAlign: "center" }}>
          <div style={{ width: "100%", aspectRatio: "1", borderRadius: "50%", overflow: "hidden", border: "10px solid #fff", boxShadow: "0 10px 26px rgba(0,0,0,.12)" }}>{cover(it.photo)}</div>
          <div style={{ marginTop: 14, fontFamily: "Cond", fontSize: s.cols === 4 ? 34 : 46, color: "#3F6B2F" }}>{it.grams}</div>
          <div style={{ fontFamily: "Mont", fontWeight: 600, fontSize: s.cols === 4 ? 20 : 26, color: "#111", textTransform: "uppercase" }}>{it.name}</div>
        </div>
      ))}
    </div>}
    {s.footTitle && <div style={{ position: "absolute", bottom: 118, left: 0, right: 0, textAlign: "center" }}>
      <div style={{ fontFamily: "Cond", fontSize: 74, color: "#111" }}>{s.footTitle}</div>
      <div style={{ fontFamily: "Mont", fontWeight: 600, fontSize: 26, color: "#3F6B2F", letterSpacing: 1 }}>{s.footSub}</div></div>}
    <Footer />
  </AbsoluteFill>
);

const L: Record<string, React.FC<{ s: Slide }>> = { split: Split, grid2: Grid2, bigtext: BigText, listgrid: ListGrid, compare: Compare, plate: Plate, phonecta: PhoneCTA,
  photo: PhotoOnly, oldnew: OldNew, quizhook: QuizHook, quizphoto: QuizPhoto, answer: Answer, cheat: Cheat };

export const WCSlide: React.FC<{ slide: Slide }> = ({ slide }) => {
  const C = L[slide.layout];
  return (<AbsoluteFill style={{ background: "#000" }}><style>{FONTS}</style>{C ? <C s={slide} /> : null}</AbsoluteFill>);
};
