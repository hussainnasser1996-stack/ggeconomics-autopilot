import React from "react";
import { AbsoluteFill, Audio, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { BRAND, C, CRT, DISPLAY, Mark, MONO, SANS, useScale, RGBSplit } from "../brand";
import { Accent, Card, CardView } from "./Cards";
import { MathScene, mathRows } from "./MathScene";

export type Clip = { src: string; from: number; dur: number; zoom?: number; x?: number };
export type Timeline = { duration: number; lines: { id: string; start: number; end: number }[]; words: { w: string; s: number; e: number }[] };
export type ShortSpec = {
  tag: string; topic: string; vo: string; timeline: Timeline; clips: Clip[]; cards: Card[];
  credit: string; endLine: string; endCard?: boolean; noBed?: boolean; noCaptions?: boolean; hideBroll?: boolean; headline?: string; sfxOn?: Record<string, string>; layout?: "full" | "feed";
  /** originality layer (27 Dec): line id drawn as a full-frame scene of our own; default "math" on versus posts
   *  (hook card is a pair), false = off */
  mathScene?: string | false;
  /** 27 Dec format mix: each format has its own signal colour (default lime = cost per hour) */
  accent?: string;
  /** 27 Dec: cut style + colour grade per format, so two formats never feel like the same video */
  look?: Look;
};

// 20 Nov review: the 1.8 s black end card was where people swiped, and it broke the Shorts loop. Default now = no end
// card, 8 frames of tail so the video loops straight back into its hook. spec.endCard: true brings the old card back.
export const END = 54; // frames of end card after VO (only with spec.endCard)
export const TAIL = 8;
export const shortFrames = (s: ShortSpec, fps = 30) => Math.ceil(s.timeline.duration * fps) + (s.endCard ? END : TAIL);

export type Look = "cost" | "guess" | "receipt" | "story" | "thennow";
const GRADE: Record<Look, string> = {
  cost: "saturate(1.08) contrast(1.05)", guess: "saturate(1.32) contrast(1.06) brightness(1.04)",
  receipt: "saturate(0.9) contrast(1.05) sepia(0.18)", story: "saturate(0.82) contrast(1.16) brightness(0.95)",
  thennow: "saturate(1.15) contrast(1.05)",
};
const OLD = "grayscale(0.75) sepia(0.6) contrast(0.95) brightness(1.02)";

/** Full-bleed B-roll: cover-crop any source; the look sets how a shot enters, how it moves and its grade.
 *  `nowAt` (thennow only) = the frame where the old-film grade switches to full colour. */
export const Broll: React.FC<{ clips: Clip[]; look?: Look; nowAt?: number }> = ({ clips, look = "cost", nowAt = 0 }) => {
  const { fps, width, height } = useVideoConfig();
  let at = 0;
  return (
    <>
      {clips.map((c, i) => {
        const from = Math.round(at * fps), d = Math.round(c.dur * fps); at += c.dur;
        return (
          <Sequence key={i} from={from} durationInFrames={d}>
            <ClipLayer c={c} d={d} w={width} h={height} look={look} first={i === 0} old={look === "thennow" ? nowAt - from : 0} />
          </Sequence>
        );
      })}
    </>
  );
};

const ClipLayer: React.FC<{ c: Clip; d: number; w: number; h: number; look: Look; first: boolean; old: number }> = ({ c, d, w, h, look, first, old }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = first ? 1 : interpolate(f, [0, 6], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const drift = interpolate(f, [0, d], [1, look === "story" ? 1.1 : 1.03], { easing: Easing.inOut(Easing.sin) });
  const punch = look === "receipt" || look === "guess" ? 1 + 0.14 * (1 - inn) : 1;      // shot lands with a small zoom-out
  const whip = look === "guess" ? (1 - inn) * 0.1 * w : 0;                              // and a short sideways whip
  const push = drift * punch * (c.zoom ?? 1);
  const flash = look === "cost" || (look === "thennow" && f >= old && f < old + 5) ? interpolate(f - (look === "cost" ? 0 : old), [0, look === "cost" ? 2 : 5], [look === "cost" ? 0.35 : 0.9, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const dip = look === "story" && !first ? 1 - interpolate(f, [0, 5], [0.45, 1], { extrapolateRight: "clamp" }) : 0;
  const grade = look === "thennow" && f < old ? OLD : GRADE[look];
  // source is 16:9; cover the frame
  const srcAR = 16 / 9, dstAR = w / h;
  const vw = dstAR < srcAR ? h * srcAR : w, vh = dstAR < srcAR ? h : w / srcAR;
  const xShift = (c.x ?? 0) * (vw - w) / 2;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <OffthreadVideo
        src={staticFile(`footage/${c.src}.mp4`)} startFrom={Math.round(c.from * fps)} muted
        style={{ position: "absolute", width: vw, height: vh, left: (w - vw) / 2 - xShift, top: (h - vh) / 2, transform: `translateX(${whip}px) scale(${push})`, filter: grade }}
      />
      {look === "story" && <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 42%, transparent 45%, rgba(0,0,0,0.55) 100%)" }} />}
      <AbsoluteFill style={{ background: "#000", opacity: dip }} />
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </AbsoluteFill>
  );
};

/** Word-by-word captions, chunks of up to 3 words, active word lime */
export const Captions: React.FC<{ words: Timeline["words"]; y: number; padL?: number; padR?: number }> = ({ words, y, padL, padR }) => {
  const accent = React.useContext(Accent);
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { u } = useScale();
  const t = f / fps;
  // chunk by max 3 words or punctuation
  const chunks: Timeline["words"][] = [];
  let cur: Timeline["words"] = [];
  // merge tokens Whisper splits ("$3" ".35", "pre" "-orders")
  const merged: Timeline["words"] = [];
  words.forEach((w) => {
    const prev = merged[merged.length - 1];
    if (prev && /^[.\-%]/.test(w.w) && !/^-$/.test(w.w)) { prev.w += w.w; prev.e = w.e; } else merged.push({ ...w });
  });
  merged.forEach((w) => {
    cur.push(w);
    if (cur.length >= 2 || /[.,?!:]$/.test(w.w)) { chunks.push(cur); cur = []; }
  });
  if (cur.length) chunks.push(cur);
  const ch = chunks.find((c, i) => t >= c[0].s - 0.05 && t < (chunks[i + 1]?.[0].s ?? c[c.length - 1].e + 0.4));
  if (!ch) return null;
  const local = (t - ch[0].s) * fps;
  const pop = interpolate(local, [0, 4], [0.85, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2)) });
  return (
    <div style={{ position: "absolute", top: y, left: padL ?? 60 * u, right: padR ?? 60 * u, display: "flex", justifyContent: "center", flexWrap: "wrap", gap: `0 ${18 * u}px`, transform: `scale(${pop})` }}>
      {ch.map((w, i) => {
        const on = t >= w.s - 0.03;
        const active = t >= w.s - 0.03 && t < w.e + 0.05;
        return (
          <span key={i} style={{
            fontFamily: SANS, fontWeight: 900, fontSize: 88 * u, textTransform: "uppercase", letterSpacing: -1 * u,
            color: active ? C.ink : on ? C.white : "rgba(255,255,255,0.45)",
            background: active ? accent : "transparent", padding: `0 ${10 * u}px`, borderRadius: 10 * u,
            WebkitTextStroke: active ? "none" : `${2 * u}px rgba(0,0,0,0.6)`,
            textShadow: active ? "none" : `0 ${4 * u}px ${18 * u}px rgba(0,0,0,0.9)`,
          }}>{w.w}</span>
        );
      })}
    </div>
  );
};

const TopBar: React.FC<{ spec: ShortSpec; total: number; padL?: number; padR?: number }> = ({ spec, total, padL = 0, padR = 0 }) => {
  const f = useCurrentFrame();
  const { u } = useScale();
  const p = f / total;
  const blink = Math.floor(f / 15) % 2 === 0;
  const { width } = useVideoConfig();
  // 11 Dec: a 43-char tag ("GOTY 2026 VS GOTY 2025 · COST PER HOUR #61") shrank its font but not its letter-spacing,
  // and the row (brand chip ~360u + tag chip) ran 14 px into the right UI zone (overlay safe FAIL). Size the tag to the
  // room actually left between padL/padR: mono glyph ~0.6em + spacing 2/26 em ≈ 0.68em per char.
  const tagRoom = width - padL - padR - 360 * u - 14 * u - 58 * u - 24 * u;
  const tagFs = Math.min(26 * u, tagRoom / (0.68 * Math.max(1, spec.tag.length)));
  return (
    <>
      <div style={{ position: "absolute", top: 0, left: 0, height: 8 * u, width: `${p * 100}%`, background: spec.accent ?? C.lime, boxShadow: `0 0 ${16 * u}px ${spec.accent ?? C.lime}` }} />
      <div style={{ position: "absolute", top: 120 * u, left: padL, right: padR, display: "flex", justifyContent: "center", gap: 14 * u, alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 * u, background: "rgba(7,7,11,0.8)", padding: `${10 * u}px ${18 * u}px`, borderRadius: 12 * u, border: `${2 * u}px solid ${C.line}` }}>
          <Mark size={30 * u} />
          <span style={{ fontFamily: DISPLAY, fontWeight: 900, fontSize: 26 * u, color: C.white, letterSpacing: 1 * u, whiteSpace: "nowrap" }}>{BRAND.name}</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 10 * u, background: spec.accent ?? C.lime, padding: `${10 * u}px ${18 * u}px`, borderRadius: 12 * u }}>
          <div style={{ width: 12 * u, height: 12 * u, borderRadius: 99, background: C.coral, opacity: blink ? 1 : 0.25 }} />
          <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: tagFs, color: C.ink, letterSpacing: tagFs * 2 / 26, whiteSpace: "nowrap" }}>{spec.tag}</span>
        </div>
      </div>
    </>
  );
};

/** Persistent headline (the topic, readable from frame 0 to the end) — benchmark: every top news Short does this */
const Headline: React.FC<{ text: string; top: number; padL: number; padR: number; voEnd: number; accent?: string }> = ({ text, top, padL, padR, voEnd, accent = C.lime }) => {
  const f = useCurrentFrame();
  const { u } = useScale();
  const o = interpolate(f, [voEnd - 8, voEnd], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top, left: padL + 40 * u, right: padR + 40 * u, textAlign: "center", opacity: o }}>
      <span style={{ fontFamily: DISPLAY, fontWeight: 900, fontSize: 54 * u, lineHeight: 1.12, color: C.white, letterSpacing: -1 * u,
        background: "rgba(7,7,11,0.82)", boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone", padding: `${4 * u}px ${16 * u}px`, borderRadius: 10 * u }}>
        {text.split("|").map((t, i) => <span key={i} style={{ color: i % 2 ? accent : C.white }}>{t}</span>)}
      </span>
    </div>
  );
};

const EndCard: React.FC<{ line: string }> = ({ line }) => {
  const f = useCurrentFrame();
  const { u } = useScale();
  const s = interpolate(f, [0, 8], [1.3, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const split = interpolate(f, [8, 20], [20, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) * u;
  const o = interpolate(f, [6, 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "rgba(7,7,11,0.92)", alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 30 * u, opacity: o }}>
      <div style={{ transform: `scale(${s})`, display: "flex", flexDirection: "column", alignItems: "center", gap: 26 * u }}>
        <Mark size={110 * u} />
        <RGBSplit amount={split}>
          <div style={{ fontFamily: DISPLAY, fontWeight: 900, fontSize: 110 * u, color: C.white, lineHeight: 0.95, textAlign: "center", whiteSpace: "pre-line" }}>{BRAND.name.replace(" ", "\n")}</div>
        </RGBSplit>
      </div>
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 30 * u, color: C.lime, letterSpacing: 4 * u, textAlign: "center" }}>{line}</div>
    </AbsoluteFill>
  );
};

export const NewsShort: React.FC<{ spec: ShortSpec }> = ({ spec }) => {
  const { fps, height } = useVideoConfig();
  const { u } = useScale();
  const total = shortFrames(spec, fps);
  const voEnd = Math.ceil(spec.timeline.duration * fps);
  const { width } = useVideoConfig();
  const compact = height / width < 1.5; // 4:5 feed or square
  const L = compact
    ? { cardBottom: height * 0.1, cardScale: 0.62, capY: height * 0.2, creditBottom: 26 * u, padL: 0, padR: 0 }
    : { cardBottom: height * 0.235, cardScale: 0.78, capY: height * 0.215, creditBottom: 360 * u, padL: width * 0.04, padR: width * 0.13 };
  // Husain 18 Nov: overlays in the middle hid the game. Text lives in two bands only:
  // top = brand + headline (+ spoken captions just under it), bottom = number card (ends above the 0.83 UI zone).
  // The middle of the frame stays clear gameplay.
  if (spec.headline) L.capY += 120 * u;
  const lineById = Object.fromEntries(spec.timeline.lines.map((l) => [l.id, l]));
  const msId = spec.mathScene === false ? null
    : spec.mathScene ?? (spec.cards[0]?.kind === "pair" && spec.cards[0].line === "hook" && lineById["math"] ? "math" : null);
  const msLine: any = msId ? lineById[msId] : null;
  const msRows = msLine ? mathRows(spec.cards, String(msLine.text ?? "")) : [];
  const ms = msLine && msRows.length ? { from: Math.round(msLine.start * fps) - 4, d: Math.round(msLine.end * fps) - Math.round(msLine.start * fps) + 12 } : null;
  return (
    <Accent.Provider value={spec.accent ?? C.lime}><AbsoluteFill style={{ background: C.ink }}>
      {!spec.hideBroll && <Broll clips={spec.clips} look={spec.look} nowAt={lineById["now"] ? Math.round(lineById["now"].start * fps) - 3 : 0} />}
      {ms && <Sequence from={ms.from} durationInFrames={ms.d}>
        <MathScene rows={msRows} d={ms.d} padL={L.padL} padR={L.padR} top={compact ? height * 0.24 : height * 0.25} u={u} />
      </Sequence>}
      {/* legibility gradients */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(7,7,11,0.75) 0%, rgba(7,7,11,0.0) 26%, rgba(7,7,11,0.0) 58%, rgba(7,7,11,0.8) 100%)" }} />
      <Audio src={staticFile(spec.vo)} />
      {!spec.noBed && <Audio src={staticFile("sfx/bed_loop.wav")} volume={(f) => interpolate(f, [0, 10, voEnd, voEnd + 20], [0, 0.16, 0.16, 0], { extrapolateRight: "clamp" })} />}
      {/* cards, keyed to VO lines */}
      {(spec.noCaptions
        ? [...spec.cards, ...spec.timeline.lines.filter((l) => !spec.cards.some((c) => c.line === l.id))
            .filter((l) => !(ms && l.id === msId)).map((l: any) => ({ kind: "text", line: l.id, text: String(l.text ?? ""), color: /\?$/.test(String(l.text ?? "").trim()) ? spec.accent ?? C.lime : undefined } as Card))]
            .sort((a, b) => (lineById[a.line]?.start ?? 0) - (lineById[b.line]?.start ?? 0))
        : spec.cards).map((c, i, all) => {
        const l = lineById[c.line]; if (!l) return null;
        const isFirst = i === 0;
        const from = isFirst ? -14 : Math.round(l.start * fps) - 3;               // hook card already on screen at frame 0
        // 27 Dec: the old card stayed up ~8 frames behind the next one (two texts on top of each other)
        const next = lineById[all[i + 1]?.line];
        const d = Math.min(Math.round(l.end * fps) + 10, next && next.start > l.start ? Math.round(next.start * fps) - 3 : Infinity) - from;
        return (
          <Sequence key={i} from={from} durationInFrames={d}>
            {/* no whoosh on text changes: Husain 17 Nov, it sounds AI-made */}
            <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: L.cardBottom, paddingLeft: L.padL, paddingRight: L.padR }}>
              <div style={{ transform: `scale(${L.cardScale})`, transformOrigin: "bottom center" }}><CardLocal card={c} d={d} u={u} /></div>
            </AbsoluteFill>
          </Sequence>
        );
      })}
      {spec.headline && <Headline text={spec.headline} top={205 * u} padL={L.padL} padR={L.padR} voEnd={spec.endCard ? voEnd : 1e9} accent={spec.accent} />}
      {/* music-only "edit" format: nobody speaks, so no word-by-word captions (Husain 17 Nov) */}
      {!spec.noCaptions && <Captions words={spec.timeline.words} y={L.capY} padL={L.padL} padR={L.padR} />}
      <TopBar spec={spec} total={total} padR={L.padR} padL={L.padL} />
      <div style={{ position: "absolute", bottom: L.creditBottom, left: L.padL, right: L.padR, textAlign: "center", fontFamily: MONO, fontSize: 20 * u, color: "rgba(255,255,255,0.55)", letterSpacing: 2 * u }}>{spec.credit}</div>
      {spec.endCard && <Sequence from={voEnd - 6}>
        <Audio src={staticFile("sfx/sting.wav")} volume={0.9} />
        <EndCard line={spec.endLine} />
      </Sequence>}
      <CRT strength={0.5} />
    </AbsoluteFill></Accent.Provider>
  );
};

const CardLocal: React.FC<{ card: Card; d: number; u: number }> = ({ card, d, u }) => {
  const f = useCurrentFrame();
  return <CardView card={card} local={f} dur={d} u={u} />;
};
