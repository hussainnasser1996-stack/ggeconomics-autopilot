import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { C, DISPLAY, GridBG, MONO } from "../brand";
import type { Card } from "./Cards";

/** 27 Dec (CEO engineering request 1, "originality layer"): the GTA versus mains reach 295-541 on TikTok but 0-228 on
 *  YouTube since 18 Dec. If YouTube is holding back reused trailer footage, the fix is more frames that are wholly ours.
 *  During the maths line the trailer is replaced by a full-frame scene of our own: the two divisions written out and a
 *  $/hour bar race (game A, game B, movie ticket). That is ~25% of a 12 s main with no third-party pixels at all.
 *  Numbers come only from the spec (hook pair card, movie pair card, the maths line's text): nothing is invented here. */

export const parsePerHour = (v: string): number | null => {
  const s = v.replace(/,/g, "");
  const cents = s.match(/(\d+(?:\.\d+)?)\s*¢/);
  if (cents) return parseFloat(cents[1]) / 100;
  const dollars = s.match(/\$\s*(\d+(?:\.\d+)?)/);
  return dollars ? parseFloat(dollars[1]) : null;
};

/** "$79.99 ÷ 57.5 hours vs $9.99 ÷ 38" → [["$79.99","57.5"],["$9.99","38"]] */
export const parseDivisions = (text: string): [string, string][] =>
  text.split(/\s+vs\.?\s+/i).map((side) => side.match(/(\$\s*[\d.,]+|[\d.,]+\s*¢)\s*÷\s*([\d.,]+)/))
    .filter((m): m is RegExpMatchArray => !!m).map((m) => [m[1].replace(/\s+/g, ""), m[2].replace(/[.,]$/, "")]);

type Row = { label: string; value: string; per: number; color: string; div?: [string, string] };

export const mathRows = (cards: Card[], lineText: string): Row[] => {
  const hook = cards.find((c) => c.kind === "pair" && c.line === "hook") as Extract<Card, { kind: "pair" }> | undefined;
  if (!hook) return [];
  const divs = parseDivisions(lineText);
  const rows: Row[] = [];
  [hook.a, hook.b].forEach((x, i) => {
    const per = parsePerHour(x.value);
    if (per !== null) rows.push({ label: x.label, value: x.value, per, color: i ? C.cyan : C.lime, div: divs.length === 2 ? divs[i] : undefined });
  });
  const movie = cards.find((c) => c.kind === "pair" && c.line !== "hook") as Extract<Card, { kind: "pair" }> | undefined;
  const mPer = movie ? parsePerHour(movie.b.value) : null;
  if (movie && mPer !== null && !rows.some((r) => r.label === movie.b.label)) rows.push({ label: movie.b.label, value: movie.b.value, per: mPer, color: C.coral });
  return rows.length >= 2 ? rows : [];
};

export const MathScene: React.FC<{ rows: Row[]; d: number; padL: number; padR: number; top: number; u: number }> = ({ rows, d, padL, padR, top, u }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(f, [0, 5, d - 6, d], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const max = Math.max(...rows.map((r) => r.per));
  const showDiv = rows.some((r) => r.div);
  const { width } = useVideoConfig();
  const room = width - padL - padR - 100 * u;
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <GridBG />
      <div style={{ position: "absolute", top, left: padL + 50 * u, right: padR + 50 * u, display: "flex", flexDirection: "column", gap: 40 * u }}>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 26 * u, color: C.dim, letterSpacing: 4 * u }}>PRICE ÷ HOURS TO BEAT</div>
        {showDiv && rows.filter((r) => r.div).map((r, i) => {
          const s = spring({ frame: f - 2 - i * 8, fps, config: { damping: 14, stiffness: 150, mass: 0.6 } });
          const eq = `${r.div![0]} ÷ ${r.div![1]}H = ${r.value.replace(/\/HR$/i, "")}`;
          const fs = Math.min(66 * u, room / (0.7 * eq.length));
          return (
            <div key={`d${i}`} style={{ opacity: s, transform: `translateX(${(1 - s) * -40 * u}px)` }}>
              <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 24 * u, color: r.color, letterSpacing: 3 * u }}>{r.label}</div>
              <div style={{ fontFamily: DISPLAY, fontWeight: 900, fontSize: fs, color: C.white, lineHeight: 1.05, whiteSpace: "nowrap" }}>
                {r.div![0]} ÷ {r.div![1]}H <span style={{ color: r.color }}>= {r.value.replace(/\/HR$/i, "")}</span>
              </div>
            </div>
          );
        })}
        <div style={{ height: 2 * u, background: C.line, margin: `${6 * u}px 0` }} />
        {rows.map((r, i) => {
          const g = spring({ frame: f - 10 - i * 7, fps, config: { damping: 18, stiffness: 80 } });
          const w = Math.max(0.015, r.per / max) * g;
          const shown = interpolate(g, [0, 1], [0, r.per], { easing: Easing.out(Easing.cubic) });
          const txt = r.per < 1 ? `${Math.round(shown * 100)}¢/HR` : `$${shown.toFixed(r.per % 1 ? 2 : 0)}/HR`;
          return (
            <div key={`b${i}`} style={{ display: "flex", flexDirection: "column", gap: 10 * u }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
                <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: 26 * u, color: C.white, letterSpacing: 2 * u, whiteSpace: "nowrap" }}>{r.label}</span>
                <span style={{ fontFamily: DISPLAY, fontWeight: 900, fontSize: 52 * u, color: r.color, whiteSpace: "nowrap" }}>{txt}</span>
              </div>
              <div style={{ height: 34 * u, background: C.ink2, borderRadius: 8 * u, overflow: "hidden" }}>
                <div style={{ height: "100%", width: `${w * 100}%`, background: r.color, borderRadius: 8 * u, boxShadow: `0 0 ${18 * u}px ${r.color}66` }} />
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
