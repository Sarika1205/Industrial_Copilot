import React from "react";

export function LogoMark({ size = 24, color = "currentColor" }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" aria-hidden="true">
      <polygon points="12,2 20.66,7 20.66,17 12,22 3.34,17 3.34,7" />
      <polyline points="6,13 9.5,13 11,8.5 13.5,16 15,13 18,13" />
    </svg>
  );
}

export default function Logo({ size = 24, color = "currentColor" }) {
  return (
    <span className="logo" style={{ color }}>
      <LogoMark size={size} color={color} />
      <span className="logo-word" style={{ fontSize: size * 0.62 }}>Industrial Copilot</span>
    </span>
  );
}
