"use client";

import { useEffect, useId, useRef, useState, type KeyboardEvent } from "react";
import { Compass, LineChart } from "lucide-react";
import { UasNormalTool } from "./uas-normal-tool";
import { UasTestWizard } from "./uas-test-wizard";
import styles from "./uas-tools-hub.module.css";

export type UasToolTab = "normal" | "wizard";

export function UasToolsHub({
  embedded = false,
  defaultTab = "normal",
}: {
  embedded?: boolean;
  defaultTab?: UasToolTab;
}) {
  const [activeTab, setActiveTab] = useState<UasToolTab>(defaultTab);
  const baseId = useId();
  const normalTabRef = useRef<HTMLButtonElement>(null);
  const wizardTabRef = useRef<HTMLButtonElement>(null);
  const normalTabId = `${baseId}-tab-normal`;
  const wizardTabId = `${baseId}-tab-wizard`;
  const normalPanelId = `${baseId}-panel-normal`;
  const wizardPanelId = `${baseId}-panel-wizard`;

  useEffect(() => {
    setActiveTab(defaultTab);
  }, [defaultTab]);

  function handleTabKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
      event.preventDefault();
      const next: UasToolTab = activeTab === "normal" ? "wizard" : "normal";
      setActiveTab(next);
      if (next === "normal") normalTabRef.current?.focus();
      else wizardTabRef.current?.focus();
    } else if (event.key === "Home") {
      event.preventDefault();
      setActiveTab("normal");
      normalTabRef.current?.focus();
    } else if (event.key === "End") {
      event.preventDefault();
      setActiveTab("wizard");
      wizardTabRef.current?.focus();
    }
  }

  return (
    <div className={styles.hub}>
      <div
        className={styles.tabBar}
        role="tablist"
        aria-label="Alat bantu interaktif persiapan UAS MSP"
        onKeyDown={handleTabKeyDown}
      >
        <button
          ref={normalTabRef}
          id={normalTabId}
          type="button"
          role="tab"
          tabIndex={activeTab === "normal" ? 0 : -1}
          aria-selected={activeTab === "normal"}
          aria-controls={normalPanelId}
          className={`${styles.tabBtn} ${activeTab === "normal" ? styles.tabBtnActive : ""}`}
          onClick={() => setActiveTab("normal")}
        >
          <LineChart size={16} aria-hidden />
          <span>Simulator Kurva Normal &amp; Tabel Z</span>
        </button>
        <button
          ref={wizardTabRef}
          id={wizardTabId}
          type="button"
          role="tab"
          tabIndex={activeTab === "wizard" ? 0 : -1}
          aria-selected={activeTab === "wizard"}
          aria-controls={wizardPanelId}
          className={`${styles.tabBtn} ${activeTab === "wizard" ? styles.tabBtnActive : ""}`}
          onClick={() => setActiveTab("wizard")}
        >
          <Compass size={16} aria-hidden />
          <span>Peta Pilih Uji Statistik</span>
        </button>
      </div>

      <div
        id={normalPanelId}
        role="tabpanel"
        aria-labelledby={normalTabId}
        hidden={activeTab !== "normal"}
      >
        {activeTab === "normal" && <UasNormalTool embedded={embedded} />}
      </div>

      <div
        id={wizardPanelId}
        role="tabpanel"
        aria-labelledby={wizardTabId}
        hidden={activeTab !== "wizard"}
      >
        {activeTab === "wizard" && (
          <UasTestWizard
            embedded={embedded}
            onOpenNormalTool={() => setActiveTab("normal")}
          />
        )}
      </div>
    </div>
  );
}
