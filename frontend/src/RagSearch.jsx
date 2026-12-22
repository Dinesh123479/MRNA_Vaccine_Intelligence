
import { useState } from "react";
import EvidenceVerification from "./EvidenceVerification";

function RagSearch() {
  const [question, setQuestion] = useState("");
  const [results, setResults] = useState([]);
  const [aiAnswer, setAiAnswer] = useState("");
  const [sources, setSources] = useState([]);

  const [loading, setLoading] = useState(false);
  const [aiLoading, setAiLoading] = useState(false);

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [aiError, setAiError] = useState("");

  // Search research documents
  const handleSearch = async () => {
    if (!question.trim()) {
      setError("Please enter a research question.");
      return;
    }

    setLoading(true);
    setError("");
    setMessage("");
    setResults([]);
    setAiAnswer("");
    setSources([]);
    setAiError("");

    try {
      const response = await fetch(
        `/api/rag-search?question=${encodeURIComponent(question.trim())}`
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Document search failed.");
      }

      if (data.status !== "success") {
        setMessage(data.message || "No matching documents found.");
      } else {
        setResults(data.results || []);
        setMessage(
          `Searched ${data.documents_searched} document(s).`
        );
      }
    } catch (err) {
      setError(err.message || "Unable to connect to backend.");
    } finally {
      setLoading(false);
    }
  };

  // Generate AI summary using RAG and Ollama Gemma
  const handleGenerateSummary = async () => {
    if (!question.trim()) {
      setAiError("Please enter a research question.");
      return;
    }

    setAiLoading(true);
    setAiError("");
    setAiAnswer("");
    setSources([]);

    try {
      const response = await fetch("/api/rag-answer", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: question.trim()
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "AI summary generation failed."
        );
      }

      if (data.status !== "success") {
        throw new Error(
          data.message || "Unable to generate AI summary."
        );
      }

      setAiAnswer(data.answer || "No answer was generated.");
      setSources(data.sources || []);

    } catch (err) {
      setAiError(
        err.message || "Unable to connect to Ollama."
      );
    } finally {
      setAiLoading(false);
    }
  };

  return (
    <div style={{ padding: "24px" }}>

      <h2>AI Research Document Search</h2>

      <p>
        Retrieve relevant research information and generate
        AI-powered educational summaries using Gemma.
      </p>

      {/* Research Question */}
      <textarea
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Enter your research question..."
        rows="4"
        style={{
          width: "100%",
          padding: "14px",
          border: "1px solid #cbd5e1",
          borderRadius: "8px",
          fontSize: "15px",
          boxSizing: "border-box"
        }}
      />

      {/* Action Buttons */}
      <div style={{
        display: "flex",
        gap: "12px",
        flexWrap: "wrap",
        marginTop: "12px"
      }}>

        <button
          onClick={handleSearch}
          disabled={loading || aiLoading}
          style={{
            padding: "12px 22px",
            backgroundColor: "#2563eb",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer"
          }}
        >
          {loading ? "Searching..." : "Search Documents"}
        </button>

        <button
          onClick={handleGenerateSummary}
          disabled={aiLoading || loading}
          style={{
            padding: "12px 22px",
            backgroundColor: "#15803d",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer"
          }}
        >
          {aiLoading ? "Generating Summary..." : "Generate AI Summary"}
        </button>

      </div>

      {/* Search Error */}
      {error && (
        <p style={{ color: "#dc2626", marginTop: "16px" }}>
          {error}
        </p>
      )}

      {/* Search Message */}
      {message && (
        <p style={{ marginTop: "16px", color: "#334155" }}>
          {message}
        </p>
      )}

      {/* Retrieved Passages */}
      {results.map((item, index) => (
        <div
          key={`${item.source}-${item.chunk}-${index}`}
          style={{
            marginTop: "18px",
            padding: "18px",
            border: "1px solid #cbd5e1",
            borderRadius: "10px",
            backgroundColor: "#ffffff"
          }}
        >
          <h3>Retrieved Passage {index + 1}</h3>

          <p>
            <strong>Source:</strong> {item.source}
          </p>

          <p>
            <strong>Passage:</strong> {item.chunk}
          </p>

          <p style={{ lineHeight: "1.6" }}>
            {item.text}
          </p>

          <p>
            <strong>Similarity Score:</strong>{" "}
            {item.similarity_score}
          </p>
        </div>
      ))}

      {/* AI Generated Summary */}
      {aiAnswer && (
        <div style={{
          marginTop: "28px",
          padding: "22px",
          border: "1px solid #86efac",
          borderRadius: "12px",
          backgroundColor: "#f0fdf4"
        }}>

          <h2 style={{ color: "#166534" }}>
            Gemma AI Research Summary
          </h2>

          <p style={{
            color: "#334155",
            lineHeight: "1.8",
            whiteSpace: "pre-wrap"
          }}>
            {aiAnswer}
          </p>

          <h3>Retrieved Sources</h3>

          {sources.length > 0 ? (
            <ul>
              {sources.map((source, index) => (
                <li key={index}>{source}</li>
              ))}
            </ul>
          ) : (
            <p>Source information was not returned.</p>
          )}

          <p style={{ color: "#64748b", fontSize: "13px" }}>
            Model: Gemma 3 (1B) via Ollama
          </p>

        </div>
      )}

      {/* AI Error */}
      {aiError && (
        <p style={{ color: "#dc2626", marginTop: "16px" }}>
          {aiError}
        </p>
      )}

      {/* AI Safety Evidence Verification */}
      {(results.length > 0 || aiAnswer) && (
        <EvidenceVerification
          results={results}
          sources={sources}
          answer={aiAnswer}
        />
      )}

      {/* Research Limitations */}
      <p style={{
        marginTop: "24px",
        color: "#64748b",
        lineHeight: "1.6"
      }}>
        Limitation: Similarity scores measure textual relevance,
        not medical accuracy or clinical importance. AI-generated
        summaries are educational only, not medical advice or
        clinical recommendations. Verify all sources independently.
      </p>

    </div>
  );
}

export default RagSearch;
