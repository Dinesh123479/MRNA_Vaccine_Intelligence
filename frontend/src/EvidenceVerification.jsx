
function EvidenceVerification({ results = [], sources = [], answer = "" }) {
  return (
    <div style={{
      marginTop: "24px",
      padding: "22px",
      background: "#ffffff",
      border: "1px solid #dbeafe",
      borderRadius: "12px"
    }}>
      <h2 style={{ color: "#1e40af" }}>
        AI Safety Evidence & Source Verification
      </h2>

      <p style={{ color: "#64748b" }}>
        Review the research passages used to generate the AI summary.
      </p>

      <div style={{
        display: "flex",
        gap: "16px",
        flexWrap: "wrap",
        margin: "20px 0"
      }}>
        <div style={{
          padding: "16px",
          background: "#eff6ff",
          borderRadius: "8px",
          flex: "1"
        }}>
          <strong>Evidence passages</strong>
          <h2>{results.length}</h2>
        </div>

        <div style={{
          padding: "16px",
          background: "#eff6ff",
          borderRadius: "8px",
          flex: "1"
        }}>
          <strong>Source documents</strong>
          <h2>{sources.length}</h2>
        </div>
      </div>

      <h3>Retrieved Research Evidence</h3>

      {results.length === 0 ? (
        <p>No evidence passages available. Search documents first.</p>
      ) : (
        results.map((item, index) => (
          <div key={`${item.source}-${item.chunk}-${index}`} style={{
            padding: "16px",
            marginTop: "12px",
            border: "1px solid #e2e8f0",
            borderRadius: "8px"
          }}>
            <strong>Evidence {index + 1}</strong>

            <p>
              <strong>Document:</strong> {item.source}
            </p>

            <p>
              <strong>Passage:</strong> {item.chunk}
            </p>

            <p style={{ lineHeight: "1.6" }}>
              {item.text}
            </p>

            <p>
              <strong>Text similarity:</strong>{" "}
              {item.similarity_score}
            </p>
          </div>
        ))
      )}

      <h3 style={{ marginTop: "24px" }}>
        Source Verification Status
      </h3>

      {sources.map((source, index) => (
        <div key={index} style={{
          padding: "12px",
          marginTop: "8px",
          background: "#f8fafc",
          borderRadius: "8px"
        }}>
          <strong>{source}</strong>
          <p style={{ color: "#b45309", marginBottom: 0 }}>
            Local educational document – external authenticity
            and clinical accuracy not independently verified.
          </p>
        </div>
      ))}

      <h3 style={{ marginTop: "24px" }}>
        Evidence Limitations
      </h3>

      <ul style={{ lineHeight: "1.8", color: "#475569" }}>
        <li>Text similarity does not establish medical accuracy.</li>
        <li>Retrieved documents may be fictional or incomplete.</li>
        <li>Reported events do not automatically prove causation.</li>
        <li>AI-generated explanations require independent review.</li>
        <li>This module does not make clinical or dosage decisions.</li>
      </ul>

      <div style={{
        marginTop: "18px",
        padding: "14px",
        background: "#fff7ed",
        borderRadius: "8px",
        color: "#9a3412"
      }}>
        <strong>Research Safety Notice</strong>
        <p>
          This is an educational research prototype using
          synthetic data and unverified educational documents.
          It is not a medical device or a source of clinical advice.
        </p>
      </div>
    </div>
  );
}

export default EvidenceVerification;
