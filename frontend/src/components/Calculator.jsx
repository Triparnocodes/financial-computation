import { useState } from "react";

export default function Calculator({ onCalculated }) {
  const [principal, setPrincipal] = useState("");
  const [rate, setRate] = useState("");
  const [years, setYears] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const calculate = async () => {
    setLoading(true);

    const res = await fetch("http://localhost:8000/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        principal: Number(principal),
        rate: Number(rate),
        years: Number(years),
      }),
    });

    const data = await res.json();
    setResult(data);
    setLoading(false);
    onCalculated(); // refresh history
  };

  return (
    <div className="bg-gray-900 p-6 rounded-xl">
      <h2 className="text-lg font-semibold mb-4">Calculator</h2>

      <input className="input" placeholder="Principal" onChange={e => setPrincipal(e.target.value)} />
      <input className="input" placeholder="Rate (%)" onChange={e => setRate(e.target.value)} />
      <input className="input" placeholder="Years" onChange={e => setYears(e.target.value)} />

      <button
        onClick={calculate}
        className="w-full bg-cyan-500 text-black py-2 rounded mt-2"
      >
        {loading ? "Calculating..." : "Calculate"}
      </button>

      {result && (
        <div className="mt-4 text-sm">
          {result.logs.map(log => (
            <p key={log.year}>
              Year {log.year} → ₹{log.balance}
            </p>
          ))}
          <p className="font-bold mt-2">
            Final Balance: ₹{result.final_balance}
          </p>
        </div>
      )}
    </div>
  );
}
