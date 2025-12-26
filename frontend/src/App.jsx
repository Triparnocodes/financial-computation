import { useState } from "react";
import Calculator from "./components/Calculator";
import History from "./components/History";

export default function App() {
  const [refresh, setRefresh] = useState(0);

  return (
    <div className="min-h-screen bg-black text-cyan-400 flex justify-center py-10">
      <div className="w-full max-w-md">
        <Calculator onCalculated={() => setRefresh(r => r + 1)} />
        <History refresh={refresh} />
      </div>
    </div>
  );
}
