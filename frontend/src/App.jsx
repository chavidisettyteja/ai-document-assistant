import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [sources, setSources] = useState("");
  const [loading, setLoading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState("");

  const uploadFile = async () => {
    if (!file) {
      alert("Please select a PDF");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setUploadStatus("Uploading PDF...");

    try {
      // const response = await fetch(
      //   "http://127.0.0.1:8000/upload",
      //   {
      //     method: "POST",
      //     body: formData,
      //   }
      // );
      const response = await fetch(
  `https://ai-document-assistant-production-ba54.up.railway.app/ask?question=${encodeURIComponent(
    currentQuestion
  )}`
);

      const data = await response.json();

      setUploadStatus(data.message);
    } catch (error) {
      setUploadStatus("Upload failed");
    }
  };

  const askQuestion = async () => {
    if (!question.trim()) return;

    const userMessage = {
      type: "user",
      text: question,
    };

    setMessages((prev) => [...prev, userMessage]);

    const currentQuestion = question;

    setQuestion("");
    setLoading(true);

    try {
      // const response = await fetch(
      //   `http://127.0.0.1:8000/ask?question=${encodeURIComponent(
      //     currentQuestion
      //   )}`
      // );
      const response = await fetch(
  `https://ai-document-assistant-production-ba54.up.railway.app/ask?question=${encodeURIComponent(
    currentQuestion
  )}`
);

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          type: "ai",
          text: data.answer,
        },
      ]);

      setSources(data.sources);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          type: "ai",
          text: "Something went wrong.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">

      <aside className="sidebar">
        <h2>📚 AI Assistant</h2>

        <div className="upload-card">
          <h3>Upload PDF</h3>

          <input
            type="file"
            accept=".pdf"
            onChange={(e) =>
              setFile(e.target.files[0])
            }
          />

          <button onClick={uploadFile}>
            Upload
          </button>

          <p className="status">
            {uploadStatus}
          </p>
        </div>

        <div className="info-card">
          <h4>Features</h4>

          <ul>
            <li>📄 PDF Upload</li>
            <li>🧠 RAG Search</li>
            <li>🤖 AI Answers</li>
            <li>🔍 Context Retrieval</li>
          </ul>
        </div>
      </aside>

      <main className="chat-area">

        <div className="header">
          <h1>AI Research Assistant</h1>
          <p>Ask questions from uploaded PDFs</p>
        </div>

        <div className="chat-container">

          {messages.length === 0 && (
            <div className="welcome">
              <h2>🚀 Welcome</h2>
              <p>
                Upload a PDF and start asking questions.
              </p>
            </div>
          )}

          {messages.map((msg, index) => (
            <div
              key={index}
              className={
                msg.type === "user"
                  ? "user-message"
                  : "ai-message"
              }
            >
              {msg.text}
            </div>
          ))}

          {loading && (
            <div className="ai-message">
              <div className="typing">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
        </div>

        <div className="input-section">

          <textarea
            placeholder="Ask a question..."
            value={question}
            onChange={(e) =>
              setQuestion(e.target.value)
            }
          />

          <button
            onClick={askQuestion}
            disabled={loading}
          >
            Send
          </button>

        </div>

        {sources && (
          <div className="sources-card">

            <h3>Retrieved Context</h3>

            <pre>{sources}</pre>

          </div>
        )}

      </main>

    </div>
  );
}

export default App;