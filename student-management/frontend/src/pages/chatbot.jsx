
import { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import './chatbot.css';

const API = 'http://127.0.0.1:8000';

function Chatbot() {
    const [message, setMessage] = useState([
        {
            role: "assistant",
            content: "Hello! How can I help you?"
        }
    ]);

    const [input, setInput] = useState("");
    const [loading, setLoading] = useState(false);

    async function sendMessage(e) {
        e.preventDefault();

        const userInput = input.trim();

        if (!userInput || loading) return;

        setMessage(prev => [
            ...prev,
            {
                role: "user",
                content: userInput
            }
        ]);

        setInput("");
        setLoading(true);

        try {
            const response = await fetch(`${API}/chat`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: userInput
                })
            });

            if (!response.ok) {
                throw new Error("Failed to get AI response");
            }

            const data = await response.json();

            setMessage(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: data.reply
                }
            ]);

        } catch (error) {
            console.error("Chatbot error:", error);

            setMessage(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: "Sorry, I couldn't connect to the AI. Please try again."
                }
            ]);

        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="chat-container">

            <h1>AI Chatbot</h1>

            <div className="chat-box">

                {message.map((msg, index) => (
                    <div
                        key={index}
                        className={`message-row ${msg.role}`}
                    >
                        {msg.role === "assistant" && (
                            <div className="bot-avatar">AI</div>
                        )}

                        <div className="message-content">
                            {msg.role === "assistant" ? (
                                <ReactMarkdown>
                                    {msg.content}
                                </ReactMarkdown>
                            ) : (
                                msg.content
                            )}
                        </div>
                    </div>
                ))}

                {loading && (
                    <div className="message-row assistant">
                        <div className="bot-avatar">AI</div>
                        <div className="message-content">
                            AI is thinking...
                        </div>
                    </div>
                )}

            </div>

            <form onSubmit={sendMessage} className="chat-form">

                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Type your message..."
                    disabled={loading}
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Sending..." : "Send"}
                </button>

            </form>

        </div>
    );
}

export default Chatbot;

