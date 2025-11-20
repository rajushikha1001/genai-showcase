// frontend/src/pages/chat.tsx
import {useState} from "react";
import {chat} from "../lib/api";

export default function ChatPage() {
  const [messages, setMessages] = useState<{role: string; content: string}[]>([]);
  const [input, setInput] = useState("");

  async function send() {
    const userMsg = {role: "user", content: input};
    const res = await chat([...messages, userMsg]);
    setMessages([...messages, userMsg, {role: "assistant", content: res.content}]);
    setInput("");
  }

  return (
    <div>
      <h1>GenAI Chat</h1>
      <div>
        {messages.map((m, i) => (<p key={i}><b>{m.role}:</b> {m.content}</p>))}
      </div>
      <input value={input} onChange={(e)=>setInput(e.target.value)} />
      <button onClick={send}>Send</button>
    </div>
  );
}
