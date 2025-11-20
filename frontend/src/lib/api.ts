// frontend/src/lib/api.ts
export async function chat(messages: {role: string; content: string}[]) {
  const r = await fetch("/api/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({messages}),
  });
  return r.json();
}
