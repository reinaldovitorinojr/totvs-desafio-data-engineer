import { useEffect, useRef, useState } from "react";

import axios from "axios";

function App() {

  const API_URL = import.meta.env.VITE_API_URL;

  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([]);

  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);

  useEffect(() => {

    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    });

  }, [messages, loading]);

  async function sendMessage() {

    if (!message.trim()) {
      return;
    }

    const userMessage = message;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userMessage
      }
    ]);

    setMessage("");

    setLoading(true);

    try {

      const response = await axios.post(
        `${API_URL}/chat`,
        {
          message: userMessage
        }
      );

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.data.response,
          source: response.data.source
        }
      ]);

    } catch (error) {

      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content:
            "Erro ao consultar o agente."
        }
      ]);

    } finally {

      setLoading(false);

    }
  }

  function handleKeyDown(e) {

    if (
      e.key === "Enter" &&
      !e.shiftKey
    ) {

      e.preventDefault();

      sendMessage();

    }
  }

  return (

    <div style={{
      height: "100vh",
      background: "#343541",
      display: "flex",
      flexDirection: "column",
      color: "white",
      fontFamily: "Arial"
    }}>

      {/* HEADER */}

      <div style={{
        padding: "20px",
        borderBottom: "1px solid #4b4c5a",
        fontSize: "20px",
        fontWeight: "bold"
      }}>
        Pokémon AI Agent
      </div>

      {/* CHAT AREA */}

      <div style={{
        flex: 1,
        overflowY: "auto",
        padding: "30px",
        display: "flex",
        flexDirection: "column",
        gap: "20px"
      }}>

        {
          messages.map((m, index) => (

            <div
              key={index}
              style={{
                display: "flex",
                justifyContent:
                  m.role === "user"
                    ? "flex-end"
                    : "flex-start"
              }}
            >

              <div style={{
                maxWidth: "70%",
                padding: "16px",
                borderRadius: "16px",
                background:
                  m.role === "user"
                    ? "#19c37d"
                    : "#444654",
                color: "white",
                lineHeight: "1.6",
                boxShadow:
                  "0 2px 8px rgba(0,0,0,0.25)"
              }}>

                <div style={{
                  fontSize: "14px",
                  fontWeight: "bold",
                  marginBottom: "8px",
                  opacity: 0.8
                }}>
                  {
                    m.role === "user"
                      ? "Você"
                      : "Agente"
                  }
                </div>

                <div>
                  {m.content}
                </div>

                {
                  m.source && (
                    <div style={{
                      marginTop: "12px",
                      fontSize: "13px",
                      opacity: 0.8
                    }}>
                      {
                        m.source ===
                        "internal_api"
                          ? "🟢 Fonte: Internal API"
                          : "🌐 Fonte: PokéAPI"
                      }
                    </div>
                  )
                }

              </div>

            </div>

          ))
        }

        {
          loading && (

            <div style={{
              display: "flex",
              justifyContent: "flex-start"
            }}>

              <div style={{
                background: "#444654",
                padding: "16px",
                borderRadius: "16px",
                color: "#ccc"
              }}>
                ⏳ Consultando agente...
              </div>

            </div>

          )
        }

        <div ref={messagesEndRef} />

      </div>

      {/* INPUT AREA */}

      <div style={{
        padding: "20px",
        borderTop: "1px solid #4b4c5a",
        background: "#40414f"
      }}>

        <div style={{
          maxWidth: "1000px",
          margin: "0 auto",
          display: "flex",
          gap: "10px"
        }}>

          <textarea
            value={message}
            onChange={(e) =>
              setMessage(e.target.value)
            }
            onKeyDown={handleKeyDown}
            rows={2}
            placeholder="Pergunte sobre Pokémon..."
            style={{
              flex: 1,
              resize: "none",
              borderRadius: "12px",
              border: "none",
              padding: "14px",
              fontSize: "16px",
              outline: "none",
              background: "#343541",
              color: "white"
            }}
          />

          <button
            onClick={sendMessage}
            disabled={loading}
            style={{
              width: "120px",
              borderRadius: "12px",
              border: "none",
              background: "#19c37d",
              color: "white",
              fontWeight: "bold",
              cursor: "pointer",
              fontSize: "16px"
            }}
          >
            {
              loading
                ? "..."
                : "Enviar"
            }
          </button>

        </div>

      </div>

    </div>

  );
}

export default App;