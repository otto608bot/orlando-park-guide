"use client";

export default function PrintChecklistButton() {
  return (
    <button
      type="button"
      onClick={() => window.print()}
      className="checklist-btn checklist-btn-secondary"
    >
      Print This Page
    </button>
  );
}
