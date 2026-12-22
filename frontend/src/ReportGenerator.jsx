
import { useState } from "react";
import "./App.css";

function ReportGenerator() {
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generateReport = async () => {
    setLoading(true);
    setError("");
    setReport(null);

    try {
      const endpoints = [
        "/api/patients",
        "/api/biomarkers",
        "/api/medical-history",
        "/api/ml-analysis",
        "/api/dosage-references"
      ];

      const responses = await Promise.all(
        endpoints.map((url) => fetch(url))
      );

      const data = await Promise.all(
        responses.map(async (response) => {
          if (!response.ok) {
            throw new Error(
              "Unable to retrieve dashboard data."
            );
          }
          return response.json();
        })
      );

      const [patients, biomarkers, history, ml, dosage] = data;

      const aiResponse = await fetch("/api/rag-answer", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question:
            "Explain the importance and limitations of vaccine safety monitoring using the supplied educational research information."
        })
      });

      const aiData = await aiResponse.json();

      if (!aiResponse.ok || aiData.status !== "success") {
        throw new Error(
          aiData.detail ||
          aiData.message ||
          "Unable to generate AI research summary."
        );
      }

      setReport({
        generatedAt: new Date().toLocaleString(),
        patients,
        biomarkers,
        history,
        ml,
        dosage,
        aiAnswer: aiData.answer,
        aiSources: aiData.sources || []
      });
    } catch (err) {
      setError(err.message || "Report generation failed.");
    } finally {
      setLoading(false);
    }
  };

  const printReport = () => {
    window.print();
  };

  const biomarkerRows =
    report?.biomarkers?.biomarker_analysis || [];

  const historyRows =
    report?.history?.medical_history_analysis || [];

  const dosageRows = Array.isArray(report?.dosage)
    ? report.dosage
    : report?.dosage?.references ||
      report?.dosage?.records ||
      [];

  const mlGroups = report?.ml?.groups || [];

  return (
    <div className="report-shell">
      <div className="report-toolbar no-print">
        <div>
          <h2>AI Research Report Generator</h2>
          <p>
            Generate a consolidated educational report
            using synthetic datasets and AI research summaries.
          </p>
        </div>

        <button
          className="report-primary-button"
          onClick={generateReport}
          disabled={loading}
        >
          {loading
            ? "Generating Report..."
            : "Generate Research Report"}
        </button>
      </div>

      {error && (
        <div className="report-error no-print">
          {error}
        </div>
      )}

      {!report && !loading && (
        <div className="report-empty no-print">
          <h3>Your research report will appear here</h3>
          <p>
            Click Generate Research Report to collect the
            available platform analysis and AI summary.
          </p>
        </div>
      )}

      {loading && (
        <div className="report-empty no-print">
          <h3>Generating your report...</h3>
          <p>
            Collecting dataset information and requesting
            the educational AI summary. This may take a moment.
          </p>
        </div>
      )}

      {report && (
        <>
          <div className="report-actions no-print">
            <span>Report generated: {report.generatedAt}</span>
            <button
              className="report-print-button"
              onClick={printReport}
            >
              Print / Save as PDF
            </button>
          </div>

          <article className="report-document" id="research-report">

            {/* COVER PAGE */}
            <section className="report-cover">
              <div className="report-cover-top">
                <span className="report-brand">
                  CLINICAL RESEARCH INTELLIGENCE
                </span>
                <span className="report-version">
                  EDUCATIONAL PROTOTYPE
                </span>
              </div>

              <div className="report-cover-content">
                <div className="report-cover-line" />

                <p className="report-eyebrow">
                  AI-POWERED RESEARCH ANALYSIS
                </p>

                <h1>
                  mRNA Vaccine
                  <br />
                  Clinical Intelligence
                </h1>

                <p className="report-cover-subtitle">
                  Research Analysis Report
                </p>

                <p className="report-cover-description">
                  An educational overview of synthetic research
                  data, biomarker categories, medical history,
                  exploratory machine learning, dosage reference
                  entries, and AI-assisted document analysis.
                </p>

                <div className="report-cover-meta">
                  <div>
                    <span>REPORT GENERATED</span>
                    <strong>{report.generatedAt}</strong>
                  </div>
                  <div>
                    <span>DATASET</span>
                    <strong>Synthetic demonstration data</strong>
                  </div>
                  <div>
                    <span>AI MODEL</span>
                    <strong>Gemma 3:1B via local Ollama</strong>
                  </div>
                </div>
              </div>

              <div className="report-cover-footer">
                <strong>mRNA Vaccine Clinical Intelligence Platform</strong>
                <span>Research prototype · Version 1.0</span>
              </div>
            </section>

            {/* REPORT CONTENT */}
            <div className="report-content">

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 01
                </p>
                <h2>Executive Overview</h2>
                <p>
                  This report consolidates the outputs of an
                  educational clinical research intelligence
                  prototype. It presents synthetic dataset
                  summaries, exploratory machine learning
                  results, regulatory reference entries, and
                  an AI-generated educational summary.
                </p>

                <div className="report-stat-grid">
                  <div className="report-stat">
                    <span>Patient records</span>
                    <strong>
                      {report.patients?.total_records ??
                        report.patients?.patients?.length ??
                        "—"}
                    </strong>
                  </div>

                  <div className="report-stat">
                    <span>Biomarker categories</span>
                    <strong>
                      {biomarkerRows.length || "—"}
                    </strong>
                  </div>

                  <div className="report-stat">
                    <span>Dosage references</span>
                    <strong>
                      {report.dosage?.total_references ??
                        dosageRows.length ??
                        "—"}
                    </strong>
                  </div>

                  <div className="report-stat">
                    <span>ML observations</span>
                    <strong>
                      {report.ml?.total_observations ?? "—"}
                    </strong>
                  </div>
                </div>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 02
                </p>
                <h2>Dataset Overview</h2>
                <p>
                  The platform uses fictional patient records
                  for demonstration and software testing.
                </p>

                <table className="report-table">
                  <tbody>
                    <tr>
                      <th>Total synthetic records</th>
                      <td>
                        {report.patients?.total_records ?? "—"}
                      </td>
                    </tr>
                    <tr>
                      <th>Records returned by API</th>
                      <td>
                        {Array.isArray(report.patients)
                          ? report.patients.length
                          : report.patients?.patients?.length ?? "—"}
                      </td>
                    </tr>
                    <tr>
                      <th>Dataset type</th>
                      <td>
                        Synthetic demonstration dataset
                      </td>
                    </tr>
                  </tbody>
                </table>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 03
                </p>
                <h2>Biomarker Category Analysis</h2>

                <p>
                  The following table shows the distribution
                  of the categories returned by the biomarker
                  analysis API.
                </p>

                <table className="report-table">
                  <thead>
                    <tr>
                      <th>Category</th>
                      <th>Record Count</th>
                      <th>Percentage</th>
                    </tr>
                  </thead>
                  <tbody>
                    {biomarkerRows.length > 0 ? (
                      biomarkerRows.map((item, index) => (
                        <tr key={index}>
                          <td>{item.category}</td>
                          <td>{item.count}</td>
                          <td>{item.percentage}%</td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan="3">
                          No category details returned.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>

                <p className="report-note">
                  {report.biomarkers?.note ||
                    "These categories are synthetic labels, not measured biomarker values."}
                </p>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 04
                </p>
                <h2>Medical History Analysis</h2>

                <table className="report-table">
                  <tbody>
                    <tr>
                      <th>Total records</th>
                      <td>
                        {report.history?.total_records ?? "—"}
                      </td>
                    </tr>
                    <tr>
                      <th>Records with history</th>
                      <td>
                        {report.history?.records_with_history ?? "—"}
                      </td>
                    </tr>
                    <tr>
                      <th>Records without history</th>
                      <td>
                        {report.history?.records_without_history ?? "—"}
                      </td>
                    </tr>
                  </tbody>
                </table>

                <h3 className="report-subheading">
                  Category Distribution
                </h3>

                <table className="report-table">
                  <thead>
                    <tr>
                      <th>Medical History Category</th>
                      <th>Record Count</th>
                    </tr>
                  </thead>
                  <tbody>
                    {historyRows.length > 0 ? (
                      historyRows.map((item, index) => (
                        <tr key={index}>
                          <td>{item.condition}</td>
                          <td>{item.count}</td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan="2">
                          No category details returned.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>

                <p className="report-note">
                  {report.history?.note || ""}
                </p>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 05
                </p>
                <h2>Machine Learning Analysis</h2>

                <div className="report-highlight">
                  <span>Algorithm</span>
                  <strong>
                    {report.ml?.algorithm || "TF-IDF + K-Means"}
                  </strong>
                </div>

                <table className="report-table">
                  <tbody>
                    <tr>
                      <th>Total observations</th>
                      <td>
                        {report.ml?.total_observations ?? "—"}
                      </td>
                    </tr>
                    <tr>
                      <th>Exploratory groups</th>
                      <td>
                        {report.ml?.number_of_groups ?? "—"}
                      </td>
                    </tr>
                  </tbody>
                </table>

                <h3 className="report-subheading">
                  Group Summary
                </h3>

                <table className="report-table">
                  <thead>
                    <tr>
                      <th>Group</th>
                      <th>Observation Count</th>
                    </tr>
                  </thead>
                  <tbody>
                    {mlGroups.length > 0 ? (
                      mlGroups.map((group, index) => (
                        <tr key={index}>
                          <td>{group.group}</td>
                          <td>{group.observation_count}</td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan="2">
                          Group details were not returned.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>

                <p className="report-note">
                  {report.ml?.limitation ||
                    "Clusters represent text similarity in a small fictional dataset. They are not clinical risk categories or medical predictions."}
                </p>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 06
                </p>
                <h2>Dosage Reference Overview</h2>

                <p>
                  The platform stores regulatory reference
                  entries for educational lookup.
                </p>

                <table className="report-table">
                  <thead>
                    <tr>
                      <th>Product</th>
                      <th>Country</th>
                      <th>Authority</th>
                      <th>Reference</th>
                    </tr>
                  </thead>
                  <tbody>
                    {dosageRows.length > 0 ? (
                      dosageRows.map((item, index) => (
                        <tr key={index}>
                          <td>
                            {item.product_name || "—"}
                          </td>
                          <td>{item.country || "—"}</td>
                          <td>
                            {item.regulatory_authority || "—"}
                          </td>
                          <td>
                            {item.reference_type || "—"}
                          </td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan="4">
                          Reference details were not returned.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>

                <p className="report-note">
                  {report.dosage?.note ||
                    "Reference entries require verification against current official, product-specific documents."}
                </p>

                <p>
                  The listed entries are not personalized
                  dosage instructions or recommendations.
                </p>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 07
                </p>
                <h2>Gemma AI Research Summary</h2>

                <div className="report-ai-summary">
                  <div className="report-ai-label">
                    AI-GENERATED EDUCATIONAL SUMMARY
                  </div>
                  <p>{report.aiAnswer}</p>
                </div>

                <h3 className="report-subheading">
                  Retrieved Sources
                </h3>

                {report.aiSources.length > 0 ? (
                  <ul className="report-source-list">
                    {report.aiSources.map((source, index) => (
                      <li key={index}>{source}</li>
                    ))}
                  </ul>
                ) : (
                  <p>No source names were returned.</p>
                )}

                <p className="report-note">
                  The AI summary is based on retrieved local
                  educational documents. Those documents and
                  generated statements have not been
                  independently verified as clinical evidence.
                </p>
              </section>

              <section className="report-section">
                <p className="report-section-label">
                  SECTION 08
                </p>
                <h2>Research Limitations</h2>

                <ul className="report-limitations">
                  <li>
                    All patient records are synthetic
                    demonstration data.
                  </li>
                  <li>
                    Biomarker categories are fictional labels,
                    not measured clinical values.
                  </li>
                  <li>
                    Machine learning groups represent text
                    similarity, not clinical risk.
                  </li>
                  <li>
                    AI summaries may contain errors and require
                    independent verification.
                  </li>
                  <li>
                    Dosage reference entries require verification
                    against current official product documents.
                  </li>
                  <li>
                    Reports of events after vaccination do not
                    independently establish causation.
                  </li>
                  <li>
                    The educational document used for retrieval
                    is not an authoritative clinical reference.
                  </li>
                </ul>
              </section>

              <section className="report-disclaimer">
                <h2>Important Safety Disclaimer</h2>
                <p>
                  This platform is an educational research
                  prototype. It does not diagnose, assess
                  individual clinical risk, recommend
                  personalized vaccine doses or schedules,
                  or replace qualified medical professionals.
                  No clinical decisions should be made using
                  this report.
                </p>
              </section>

              <footer className="report-document-footer">
                <strong>
                  mRNA Vaccine Clinical Intelligence Platform
                </strong>
                <span>
                  Educational Research Report · {report.generatedAt}
                </span>
              </footer>
            </div>
          </article>
        </>
      )}
    </div>
  );
}

export default ReportGenerator;
