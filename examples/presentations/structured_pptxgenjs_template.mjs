/**
 * Reference Pattern: Structured PptxGenJS Presentation
 * Sources:
 *   - https://github.com/gitbrent/PptxGenJS (MIT)
 *   - https://github.com/anthropics/skills/tree/main/skills/pptx (Apache-2.0)
 *
 * Install: npm install pptxgenjs
 * Run:     node structured_pptxgenjs_template.mjs
 * Post-QA: Apply theme via anthropics/skills/pptx scripts/apply_theme.js,
 *          validate with scripts/office/validate.py, and visually inspect PNG renders!
 */

import PptxGenJS from "pptxgenjs";

const THEME = {
  name: "Teal Trust",
  headFontFace: "Cambria", // safe-list serif header
  bodyFontFace: "Calibri", // safe-list sans body
  colors: {
    dk1: "0F172A",
    lt1: "FFFFFF",
    dk2: "334155",
    lt2: "F1F5F9",
    accent1: "028090",
    accent2: "00A896",
    accent3: "02C39A",
    accent4: "1E293B",
    accent5: "64748B",
    accent6: "94A3B8",
    hlink: "028090",
    folHlink: "475569",
  },
};

async function buildDeck() {
  const pres = new PptxGenJS();
  // Always set layout explicitly! Default LAYOUT_16x9 is 10" x 5.625", not 13.3" x 7.5"
  pres.layout = "LAYOUT_WIDE";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Executive Quarterly Snapshot";
  pres.author = "Agent Skill Library";

  const C = pres.SchemeColor;

  // Define reusable slide layout (never put '&' unescaped in masterName/title!)
  pres.defineSlideMaster({
    title: "CONTENT_LIGHT",
    background: { color: THEME.colors.lt1 },
    objects: [
      {
        placeholder: {
          options: {
            name: "title",
            type: "title",
            x: 0.7,
            y: 0.5,
            w: 11.9,
            h: 0.85,
            fontSize: 36,
            bold: true,
            color: THEME.colors.dk1,
            valign: "middle",
          },
          text: "",
        },
      },
    ],
    slideNumber: { x: 12.2, y: 6.9, color: THEME.colors.accent5, fontSize: 10 },
  });

  pres.addSection({ title: "Overview" });

  // Slide 1: Dark Title Slide
  const titleSlide = pres.addSlide({ sectionTitle: "Overview" });
  titleSlide.background = { color: THEME.colors.dk1 }; // Hex without "#" or alpha!
  titleSlide.addText("Executive Quarterly Snapshot", {
    x: 0.9,
    y: 2.3,
    w: 11.5,
    h: 1.2,
    fontSize: 44,
    bold: true,
    fontFace: THEME.headFontFace,
    color: THEME.colors.lt1,
    isTextBox: true,
    margin: 0,
  });
  titleSlide.addText("Q4 Performance, Key Insights, and Next-Quarter Priorities", {
    x: 0.9,
    y: 3.6,
    w: 9.5,
    h: 0.6,
    fontSize: 18,
    color: THEME.colors.accent6,
    isTextBox: true,
    margin: 0,
  });
  titleSlide.addNotes("Welcome stakeholders and outline the three core decisions for Q1.");

  // Slide 2: Structured Native Chart Slide
  const chartSlide = pres.addSlide({ masterName: "CONTENT_LIGHT", sectionTitle: "Overview" });
  chartSlide.addText("Revenue grew consistently across all four quarters", {
    placeholder: "title",
  });
  chartSlide.addChart(
    pres.ChartType.bar,
    [
      {
        name: "ARR ($M)",
        labels: ["Q1", "Q2", "Q3", "Q4"],
        values: [2.1, 2.8, 3.6, 4.9],
      },
    ],
    {
      x: 0.7,
      y: 1.7,
      w: 7.8,
      h: 4.7,
      barDir: "col",
      chartColors: [THEME.colors.accent1],
      showTitle: true,
      title: "Annual Recurring Revenue ($M)",
      titleFontFace: "+mj-lt",
      showValue: true,
      dataLabelPosition: "outEnd", // Safe on non-stacked charts; use ctr/inEnd/inBase if stacked!
      showLegend: false,
      catAxisLabelColor: THEME.colors.dk2,
      valAxisLabelColor: THEME.colors.dk2,
      catAxisLabelFontFace: "+mn-lt",
      valAxisLabelFontFace: "+mn-lt",
      valGridLine: { color: "E2E8F0", size: 0.5 },
      catGridLine: { style: "none" },
    }
  );
  chartSlide.addText(
    [
      { text: "Key Takeaway\n", options: { bold: true, fontSize: 18, color: C.text1 } },
      {
        text: "Enterprise expansion and lower churn drove a 36% Q4 jump compared with Q3.",
        options: { fontSize: 15, color: C.text2 },
      },
    ],
    { x: 9.0, y: 2.3, w: 3.6, h: 2.8, isTextBox: true, valign: "top" }
  );
  chartSlide.addNotes("Point out Q4 expansion acceleration — note placeholder metrics are illustrative.");

  await pres.writeFile({ fileName: "executive-snapshot.pptx" });
  console.log("Wrote executive-snapshot.pptx — next run apply_theme.js & validate.py!");
}

buildDeck().catch((err) => {
  console.error(err);
  process.exit(1);
});
