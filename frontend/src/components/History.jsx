import { useEffect, useState } from "react";

export default function History({ refresh }) {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/history")
      .then(res => res.json())
      .then(data => setHistory(data));
  }, [refresh]);

  return (
    <div className="bg-gray-900 p-6 rounded-xl mt-6">
      <h2 className="text-lg font-semibold mb-4">History</h2>

      {history.length === 0 && (
        <p className="text-gray-400">No records yet.</p>
      )}

      {history.map(item => (
        <div
          key={item.id}
          className="border border-cyan-700 p-3 rounded mb-2"
        >
          <p>Principal: ₹{item.principal}</p>
          <p>Rate: {item.rate}%</p>
          <p>Years: {item.years}</p>
          <p className="font-semibold">
            Final: ₹{item.final_balance}
          </p>
        </div>
      ))}
    </div>
  );
}
