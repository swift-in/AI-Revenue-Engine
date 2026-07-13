import { useState } from "react";
import axios from "axios";
import "./App.css";
import logo from "./assets/navora-logo.png";

function App() {
  const [query, setQuery] = useState("");
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState("leads");
  const [history, setHistory] = useState([]);

  const generateLeads = async () => {
    if (!query.trim()) {
      setHistory(prev => [query, ...prev.slice(0,4)]);
      alert("Enter a search query");
      return;
    }

    setLoading(true);

    try {
      const response = await axios.post(
        `https://ai-revenue-engine-cn5a.onrender.com/generate-leads?query=${query}`
      );

      setData(response.data);
    } catch (error) {
      console.log(error);
      alert("Backend Error");
    }

    setLoading(false);
  };

  const downloadCSV = async () => {
    if (!query.trim()) {
      alert("Generate leads first");
      return;
    }
    

    try {
      const response = await axios.post(
        `https://ai-revenue-engine-cn5a.onrender.com/download-csv?query=${query}`,
        {},
        {
          responseType: "blob",
        }
      );

      const url = window.URL.createObjectURL(
        new Blob([response.data])
      );

      const link = document.createElement("a");

      link.href = url;
      link.setAttribute("download", "leads.csv");

      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      console.log(error);
      alert("CSV Download Failed");
    }
  };

  const downloadPDF = async () => {
  if (!query.trim()) {
    alert("Generate leads first");
    return;
  }

  try {
    const response = await axios.post(
      `https://ai-revenue-engine-cn5a.onrender.com/download-pdf?query=${query}`,
      {},
      {
        responseType: "blob",
      }
    );

    const url = window.URL.createObjectURL(
      new Blob([response.data])
    );

    const link = document.createElement("a");

    link.href = url;
    link.setAttribute(
      "download",
      "Navora_Report.pdf"
    );

    document.body.appendChild(link);
    link.click();
    link.remove();

  } catch (error) {
    console.log(error);
    alert("PDF Download Failed");
  }
};

  const copyOutreach = (text) => {
    navigator.clipboard.writeText(text);
    alert("Outreach copied");
  };

  return (
     <div className="container">
     <div className="stats-container"></div>

      <div className="hero">

        {data?.scores && (
  <div className="top-leads-card">

    <h2>🏆 Top Opportunities</h2>

    {data.scores
      .sort((a, b) => b.score - a.score)
      .slice(0, 3)
      .map((lead, index) => (
        <p key={index}>
          #{index + 1} {lead.company} — {lead.score}
        </p>
      ))}
  </div>
)}

        <img
  src={logo}
  alt="Navora AI"
  className="logo"
/>

        <h1 className="title">
  AI Lead Generation Platform
</h1>

<p className="subtitle">
  Discover High-Value Businesses • Analyze Growth Potential • Generate Personalized Outreach
</p>

<div className="hero-badge">
  Powered by Navora AI
</div>

      <div className="search-box">

        <input
          type="text"
          placeholder="Search any business type and location"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
           />

        <button onClick={generateLeads}>
          🚀 Find Opportunities
        </button>

        <button onClick={downloadCSV}>
          📥 Download CSV
        </button>

        <button onClick={downloadPDF}>
  📄 Download PDF
</button>

    

      </div>


      </div>

      {loading && (
        <div className="loading">

          <h2>🤖 AI Agents Working...</h2>

          <p>✅ Finding Businesses</p>
          <p>✅ Finding Websites</p>
          <p>✅ Finding Contacts</p>
          <p>✅ Researching Companies</p>
          <p>✅ Scoring Leads</p>
          <p>✅ Generating Outreach</p>
          <p>✅ Creating Report</p>

        </div>
      )}

      {data && (
        <>
          <div className="tabs">

            <button onClick={() => setActiveTab("leads")}>
              📊 Leads
            </button>

            <button onClick={() => setActiveTab("opportunities")}>
              🏆 Opportunities
            </button>

            <button onClick={() => setActiveTab("research")}>
              🔍 Research
            </button>

            <button onClick={() => setActiveTab("outreach")}>
              ✉ Outreach
            </button>

            <button onClick={() => setActiveTab("report")}>
              📄 Report
            </button>

            <button onClick={() => setActiveTab("strategy")}>
              📈 Strategy
              </button>

          </div>

          <div className="results">

            <div className="stats-container">

              <div className="stat-card">
                <h3>🔥 HOT</h3>
                <p>{data.analytics?.hot || 0}</p>
              </div>

              <div className="stat-card">
                <h3>🟡 WARM</h3>
                <p>{data.analytics?.warm || 0}</p>
              </div>

              <div className="stat-card">
                <h3>❄️ COLD</h3>
                <p>{data.analytics?.cold || 0}</p>
              </div>

              <div className="stat-card">
                <h3>📈 AVG SCORE</h3>
                <p>{data.analytics?.avg_score || 0}</p>
              </div>

              <div className="stat-card">
                <h3>📊 LEADS</h3>
                <p>{data.analytics?.total_leads || 0}</p>
              </div>

              <div className="stat-card">
                <h3>🌐 WEBSITES</h3>
                <p>{data.analytics?.websites_found || 0}</p>
              </div>

              <div className="stat-card">
                <h3>📞 CONTACTS</h3>
                <p>{data.analytics?.contacts_found || 0}</p>
              </div>

            </div>

            {activeTab === "leads" && (
              <>
                <h2>📊 Leads Found</h2>

                {data.leads?.map((lead, index) => {

                  const contact =
                    data.contacts?.[index];

                  const score =
                    data.scores?.find(
                      (s) =>
                        s.company === lead.company
                    );

                  return (
                    <div className="card" key={index}>

                      <h2>{lead.company}</h2>

                      <p>⭐ Rating: {lead.rating}</p>

                      <p>📍 {lead.address}</p>

                      <p>
                        🌐 Website: {lead.website || "Not Found"}
                      </p>

                      <p>
                        📧 Email: {contact?.email || "Not Found"}
                      </p>

                      <p>
                        📞 Phone: {contact?.phone || "Not Found"}
                      </p>

                      <p>
                        🎯 Score: {score?.score || 0}
                      </p>

                      <p>
                        🔥 Priority: {score?.priority || "N/A"}
                      </p>

                    </div>
                  );
                })}
              </>
            )}

            {activeTab === "opportunities" && (
              <>
                <h2>🏆 Top Opportunities</h2>

                {data.scores
                  ?.filter(
                    (s) =>
                      s.priority === "HOT" ||
                      s.priority === "WARM"
                  )
                  .sort(
                    (a, b) =>
                      b.score - a.score
                  )
                  .map((lead, index) => (
                    <div
                      className="card"
                      key={index}
                    >
                      <h2>{lead.company}</h2>

                      <p>
                        🎯 Score: {lead.score}
                      </p>

                      <p>
                        🔥 Priority: {lead.priority}
                      </p>
                    </div>
                  ))}
              </>
            )}


          {activeTab === "strategy" && (
  <>
    <h2>📈 AI Sales Strategy</h2>

    {data.strategies?.map((item, index) => (
      <div className="card" key={index}>

        <h2>{item.company}</h2>

        <p>
          🎯 <strong>Recommended Service:</strong>{" "}
          {item.recommended_service}
        </p>

        <p>
          💰 <strong>Expected ROI:</strong>{" "}
          {item.expected_roi}
        </p>

        <p>
          💵 <strong>Pricing:</strong>{" "}
          {item.pricing}
        </p>

        <p>
          🚀 <strong>Closing Probability:</strong>{" "}
          {item.closing_probability}
        </p>

      </div>
    ))}
  </>
)}




            {activeTab === "research" && (
              <>
                <h2>🔍 Research Results</h2>

                {data.research?.map((item, index) => (
                  <div className="card" key={index}>

                    <h3>{item.company}</h3>

                    <pre>
                      {item.analysis}
                    </pre>

                  </div>
                ))}
              </>
            )}

            {activeTab === "outreach" && (
              <>
                <h2>✉ Outreach Messages</h2>

                {data.outreach?.map((item, index) => (
                  <div className="card" key={index}>

                    <h3>{item.company}</h3>

                    <pre>
                      {item.outreach}
                    </pre>

                    <button
                      onClick={() =>
                        copyOutreach(
                          item.outreach
                        )
                      }
                    >
                      📋 Copy Outreach
                    </button>

                  </div>
                ))}
              </>
            )}

            {activeTab === "report" && (
              <>
                <h2>📄 Final Report</h2>

                <div className="card">
                  <pre>
                    {data.report}
                  </pre>
                </div>
              </>
            )}

          </div>
        </>
      )}

    </div>
  );
}
export default App;