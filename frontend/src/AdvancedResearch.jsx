
import { useState } from "react";

function AdvancedResearch() {
  const [results, setResults] = useState({});
  const [loading, setLoading] = useState("");
  const [question, setQuestion] = useState("");
  const [dashboardReady, setDashboardReady] = useState(false);

  const runApi = async (name, url, method = "GET") => {
    setLoading(name);

    try {
      const response = await fetch(url, { method });
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || `Request failed: ${response.status}`);
      }

      setResults((previous) => ({
        ...previous,
        [name]: data
      }));

      if (name === "Combined Dashboard") {
        setDashboardReady(true);
      }
    } catch (error) {
      setResults((previous) => ({
        ...previous,
        [name]: { status: "error", message: error.message }
      }));
    } finally {
      setLoading("");
    }
  };

  const renderResult = (name) => {
    if (!results[name]) return null;

    return (
      <pre className="api-result">
        {JSON.stringify(results[name], null, 2)}
      </pre>
    );
  };

  const actionButton = (name, url, method = "GET") => (
    <button
      className="nav-item"
      disabled={loading !== ""}
      onClick={() => runApi(name, url, method)}
    >
      {loading === name ? "Running..." : name}
    </button>
  );

  return (
    <div>
      <section className="panel">
        <h2>Supervised Machine Learning</h2>
        <p>
          Educational classification analysis using fictional
          research records and supplied Reaction_Score labels.
        </p>
        {actionButton("Supervised ML", "/api/supervised-ml")}
        {renderResult("Supervised ML")}
      </section>

      <section className="panel">
        <h2>Self-Attention Analysis</h2>
        <p>
          Explore illustrative Query, Key, Value and
          scaled dot-product attention calculations.
        </p>
        {actionButton("Self-Attention", "/api/attention")}
        {renderResult("Self-Attention")}
      </section>

      <section className="panel">
        <h2>ChromaDB Document Retrieval</h2>
        <p>Build the local educational document index.</p>
        {actionButton("Build ChromaDB Index", "/api/chroma-index", "POST")}

        <h3>Search Documents</h3>
        <input
          type="text"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Enter a question about the course documents"
        />
        <button
          className="nav-item"
          disabled={!question.trim() || loading !== ""}
          onClick={() =>
            runApi(
              "Document Search",
              `/api/chroma-search?question=${encodeURIComponent(question)}`
            )
          }
        >
          {loading === "Document Search" ? "Searching..." : "Search"}
        </button>
        {renderResult("Build ChromaDB Index")}
        {renderResult("Document Search")}

        <h3>Five Retrieval Tests</h3>
        {actionButton("Retrieval Tests", "/api/chroma-tests")}
        {renderResult("Retrieval Tests")}
      </section>

      <section className="panel">
        <h2>Structured Research Reports</h2>
        <p>
          Generate Pydantic-validated JSON and Markdown
          educational research reports.
        </p>
        {actionButton(
          "Generate Structured Reports",
          "/api/structured-report",
          "POST"
        )}
        {renderResult("Generate Structured Reports")}
      </section>

      <section className="panel">
        <h2>Combined Research Dashboard</h2>
        <p>
          Generate a figure containing the ROC curve,
          illustrative attention heatmap and retrieval latency chart.
        </p>
        {actionButton(
          "Combined Dashboard",
          "/api/combined-dashboard",
          "POST"
        )}
        {renderResult("Combined Dashboard")}

        {dashboardReady && (
          <div>
            <h3>Generated Dashboard Figure</h3>
            <img
              src="/api/combined-dashboard/image"
              alt="Combined research dashboard"
              style={{ width: "100%", borderRadius: "10px" }}
            />
          </div>
        )}
      </section>

      <p className="safety-box">
        Educational research prototype only. The classifier
        is not a clinical risk predictor. Retrieved documents
        are course materials and are not verified clinical guidance.
        This platform does not provide diagnosis or personalized
        vaccine dosage recommendations.
      </p>
    </div>
  );
}

export default AdvancedResearch;
