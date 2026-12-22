
import { useEffect, useState } from "react";
import "./App.css";

import RagSearch from "./RagSearch";
import ReportGenerator from "./ReportGenerator";
import AdvancedResearch from "./AdvancedResearch";

function App() {
  const [activeSection, setActiveSection] = useState("Dashboard");

  const [backendStatus, setBackendStatus] = useState(false);
  const [dashboard, setDashboard] = useState({});
  const [patients, setPatients] = useState([]);
  const [biomarkers, setBiomarkers] = useState({});
  const [medicalHistory, setMedicalHistory] = useState({});
  const [dosageReferences, setDosageReferences] = useState([]);
  const [mlAnalysis, setMlAnalysis] = useState(null);

  const [error, setError] = useState("");

  // Load existing backend data
  useEffect(() => {
    const loadData = async () => {
      try {
        const endpoints = [
          ["/health", setBackendStatus],
          ["/api/dashboard", setDashboard],
          ["/api/patients", setPatients],
          ["/api/biomarkers", setBiomarkers],
          ["/api/medical-history", setMedicalHistory],
          ["/api/dosage-references", setDosageReferences],
          ["/api/ml-analysis", setMlAnalysis]
        ];

        const responses = await Promise.all(
          endpoints.map(async ([url, setter]) => {
            const response = await fetch(url);

            if (!response.ok) {
              throw new Error(`Failed to load ${url}`);
            }

            const data = await response.json();
            return { setter, data };
          })
        );

        responses.forEach(({ setter, data }) => {
          if (setter === setBackendStatus) {
            setter(true);
          } else {
            setter(data);
          }
        });

        setError("");
      } catch (err) {
        setBackendStatus(false);
        setError(err.message);
      }
    };

    loadData();
  }, []);

  // Normalize API response formats
  const patientList = Array.isArray(patients)
    ? patients
    : patients?.patients || patients?.records || [];

  const dosageList = Array.isArray(dosageReferences)
    ? dosageReferences
    : dosageReferences?.references || dosageReferences?.records || [];

  const biomarkerList = Array.isArray(biomarkers)
    ? biomarkers
    : biomarkers?.biomarker_analysis ||
      biomarkers?.categories ||
      biomarkers?.biomarkers ||
      [];

  const historyCategories =
    medicalHistory?.medical_history_analysis ||
    medicalHistory?.categories ||
    medicalHistory?.history ||
    [];

  const historyList = Array.isArray(historyCategories)
    ? historyCategories.map((item) => ({
        name: item.condition || item.name || item.category,
        count: item.count
      }))
    : Object.entries(historyCategories).map(([name, count]) => ({
        name,
        count
      }));

  const totalPatients =
    dashboard?.total_patients ??
    dashboard?.total_records ??
    patients?.total_records ??
    patientList.length;

  const totalBiomarkers =
    dashboard?.biomarker_categories ??
    biomarkers?.category_count ??
    biomarkerList.length;

  const patientsWithHistory =
    dashboard?.records_with_history ??
    medicalHistory?.records_with_history ??
    medicalHistory?.with_history ??
    medicalHistory?.patients_with_history ??
    0;

  const totalDosageReferences =
    dashboard?.dosage_references ??
    dosageReferences?.total_references ??
    dosageList.length;

  const getPercentage = (item) => {
    if (item.percentage !== undefined) return item.percentage;

    const total = biomarkers?.total_records || patientList.length || 1;

    return Math.round(((item.count || 0) / total) * 100);
  };

  // Dashboard
  const renderDashboard = () => (
    <>
      <section className="welcome-section">
        <h1>Welcome to Clinical Intelligence</h1>
        <p>
          Research-based vaccine safety and clinical data
          intelligence platform.
        </p>
      </section>

      <section className="stats-grid">
        <div className="stat-card">
          <h3>Total Research Records</h3>
          <h2>{totalPatients}</h2>
        </div>

        <div className="stat-card">
          <h3>Biomarker Categories</h3>
          <h2>{totalBiomarkers}</h2>
        </div>

        <div className="stat-card">
          <h3>Records With Medical History</h3>
          <h2>{patientsWithHistory}</h2>
        </div>

        <div className="stat-card">
          <h3>Dosage References</h3>
          <h2>{totalDosageReferences}</h2>
        </div>
      </section>

      <section className="content-grid">
        <div className="panel">
          <h2>Platform Overview</h2>
          <p>
            The platform combines structured research-data
            analysis, machine learning, document retrieval,
            and evidence-based AI summaries.
          </p>
          <p>
            All current patient records are fictional
            demonstration data.
          </p>
        </div>

        <div className="panel">
          <h2>System Status</h2>

          <div className="status-row">
            <span>Backend API</span>
            <strong>
              {backendStatus ? "Connected" : "Disconnected"}
            </strong>
          </div>

          <div className="status-row">
            <span>Machine Learning</span>
            <strong>
              {mlAnalysis?.status === "success"
                ? "Available"
                : "Check required"}
            </strong>
          </div>

          <div className="status-row">
            <span>RAG Search</span>
            <strong>Available</strong>
          </div>
        </div>
      </section>
    </>
  );

  // Patient Data
  const renderPatients = () => (
    <section className="panel">
      <h2>Patient Data Analysis</h2>
      <p>Fictional research records used for platform testing.</p>

      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Record ID</th>
              <th>Age Group</th>
              <th>Vaccine Platform</th>
              <th>Dose Number</th>
              <th>Prior Reaction</th>
              <th>Medical History</th>
              <th>Biomarker Category</th>
            </tr>
          </thead>

          <tbody>
            {patientList.map((patient, index) => (
              <tr key={patient.record_id || index}>
                <td>{patient.record_id}</td>
                <td>{patient.age_group}</td>
                <td>{patient.vaccine_platform}</td>
                <td>{patient.dose_number}</td>
                <td>{patient.prior_reaction}</td>
                <td>{patient.medical_history}</td>
                <td>{patient.biomarker_category}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );

  // Biomarker Analysis
  const renderBiomarkers = () => (
    <section className="panel">
      <h2>Biomarker Analysis</h2>
      <p>
        Distribution of biomarker categories in the synthetic dataset.
      </p>

      {biomarkerList.map((item, index) => (
        <div className="bar-item" key={index}>
          <div className="bar-label">
            <span>{item.category || item.name}</span>
            <strong>
              {item.count} ({getPercentage(item)}%)
            </strong>
          </div>

          <div className="bar-background">
            <div
              className="bar-fill"
              style={{ width: `${getPercentage(item)}%` }}
            />
          </div>
        </div>
      ))}

      <p className="safety-box">
        These are synthetic category labels, not measured
        biomarker values or clinical findings.
      </p>
    </section>
  );

  // Medical History
  const renderMedicalHistory = () => (
    <section className="panel">
      <h2>Medical History Analysis</h2>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Records</h3>
          <h2>
            {medicalHistory.total_records ?? patientList.length}
          </h2>
        </div>

        <div className="stat-card">
          <h3>With History</h3>
          <h2>
            {medicalHistory.records_with_history ??
              medicalHistory.with_history ??
              medicalHistory.patients_with_history ??
              0}
          </h2>
        </div>

        <div className="stat-card">
          <h3>Without History</h3>
          <h2>
            {medicalHistory.records_without_history ??
              medicalHistory.without_history ??
              0}
          </h2>
        </div>
      </div>

      <h3>Medical History Categories</h3>

      {historyList.map((item, index) => (
        <div className="bar-item" key={index}>
          <div className="bar-label">
            <span>{item.name || item.category}</span>
            <strong>{item.count}</strong>
          </div>

          <div className="bar-background">
            <div
              className="bar-fill"
              style={{
                width: `${
                  (item.count / Math.max(totalPatients, 1)) * 100
                }%`
              }}
            />
          </div>
        </div>
      ))}

      <p className="safety-box">
        Medical history categories are fictional examples
        and are not used to determine individual vaccine safety.
      </p>
    </section>
  );

  // Dosage References
  const renderDosage = () => (
    <section className="panel">
      <h2>Vaccine Dosage Intelligence</h2>

      <p>
        Official product information references for
        research and documentation.
      </p>

      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Product</th>
              <th>Manufacturer</th>
              <th>Country</th>
              <th>Authority</th>
              <th>Reference Type</th>
              <th>Official Source</th>
            </tr>
          </thead>

          <tbody>
            {dosageList.map((item, index) => (
              <tr key={index}>
                <td>{item.product_name}</td>
                <td>{item.manufacturer}</td>
                <td>{item.country}</td>
                <td>{item.regulatory_authority}</td>
                <td>{item.reference_type}</td>
                <td>
                  <a
                    href={item.official_source}
                    target="_blank"
                    rel="noreferrer"
                  >
                    View Source
                  </a>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="reference-panel">
        <strong>Important:</strong> These entries currently
        point to regulatory source directories. They are not
        verified product-specific dosage documents. Verify
        the exact product, population, and document date.
      </div>

      <p className="safety-box">
        This module does not calculate or recommend
        personalized vaccine doses.
      </p>
    </section>
  );

  // AI Safety Intelligence
  const renderAISafety = () => (
    <>
      <section className="panel">
        <h2>Machine Learning Research Analysis</h2>

        <p>
          Exploratory analysis of fictional research
          observations using machine learning.
        </p>

        {mlAnalysis?.status === "success" ? (
          <>
            <div className="stats-grid">
              <div className="stat-card">
                <h3>Total Observations</h3>
                <h2>{mlAnalysis.total_observations}</h2>
              </div>

              <div className="stat-card">
                <h3>Exploratory Groups</h3>
                <h2>{mlAnalysis.number_of_groups}</h2>
              </div>
            </div>

            <h3>Observation Groups</h3>

            {mlAnalysis.groups?.map((group) => (
              <div className="bar-item" key={group.group}>
                <div className="bar-label">
                  <span>Group {group.group}</span>
                  <strong>
                    {group.observation_count} observations
                  </strong>
                </div>

                <div className="bar-background">
                  <div
                    className="bar-fill"
                    style={{
                      width: `${
                        (group.observation_count /
                          Math.max(mlAnalysis.total_observations, 1)) *
                        100
                      }%`
                    }}
                  />
                </div>
              </div>
            ))}

            <p>
              <strong>Algorithm:</strong> {mlAnalysis.algorithm}
            </p>

            <div className="safety-box">
              <strong>ML Analysis Limitation</strong>
              <p>{mlAnalysis.limitation}</p>
            </div>
          </>
        ) : (
          <p>
            Machine learning analysis is not currently available.
          </p>
        )}
      </section>

      <section className="panel">
        <h2>AI Research Document Search</h2>
        <p>
          Retrieve relevant passages from research documents
          using the RAG engine.
        </p>

        <RagSearch />
      </section>

      <section className="panel">
        <h2>AI Safety Intelligence</h2>

        <p>
          This module supports research summaries and
          evidence-based safety signal exploration.
        </p>

        <div className="safety-box">
          AI-generated findings must be checked against
          authoritative evidence and reviewed by qualified
          professionals. A reported event does not by itself
          establish that a vaccine caused it.
        </div>

        <h3>AI Components</h3>

        <ul>
          <li>Machine learning research-data analysis</li>
          <li>Medical document retrieval (RAG)</li>
          <li>Evidence-based language model summaries</li>
          <li>Source citations and limitations</li>
          <li>AI safety evidence verification</li>
        </ul>
      </section>
    </>
  );

  // Advanced Research Modules
  const renderAdvancedResearch = () => (
    <AdvancedResearch />
  );

  // Existing Research Reports
  const renderReports = () => (
    <section className="panel">
      <ReportGenerator />
    </section>
  );

  // Sidebar sections
  const sections = {
    Dashboard: renderDashboard,
    "Patient Data Analysis": renderPatients,
    "Biomarker Analysis": renderBiomarkers,
    "Medical History": renderMedicalHistory,
    "Dosage Intelligence": renderDosage,
    "AI Safety Intelligence": renderAISafety,
    "Advanced Research Modules": renderAdvancedResearch,
    Reports: renderReports
  };

  const menuItems = Object.keys(sections);

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="brand">
          <h2>mRNA Intelligence</h2>
          <p>Clinical Research Platform</p>
        </div>

        <div className="menu-heading">MAIN MENU</div>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              className={`nav-item ${
                activeSection === item ? "active" : ""
              }`}
              onClick={() => setActiveSection(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          Version 1.0.0
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <h2>{activeSection}</h2>

          <div className="backend-status">
            <span>
              {backendStatus
                ? "● Backend Connected"
                : "● Backend Disconnected"}
            </span>
          </div>
        </header>

        {error && (
          <div className="error-box">
            Backend connection error: {error}
          </div>
        )}

        {sections[activeSection]()}

        <footer className="footer">
          mRNA Vaccine Clinical Intelligence Platform

          <p>
            Educational research prototype. Not intended
            for clinical diagnosis or treatment decisions.
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;
