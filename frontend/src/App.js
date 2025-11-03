import React, { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [expenses, setExpenses] = useState([]);
  const [title, setTitle] = useState("");
  const [amount, setAmount] = useState("");

  const fetchExpenses = async () => {
    const res = await axios.get("/api/expenses");
    setExpenses(res.data);
  };

  const addExpense = async (e) => {
    e.preventDefault();
    await axios.post("/api/expenses", { title, amount });
    setTitle("");
    setAmount("");
    fetchExpenses();
  };

  useEffect(() => { fetchExpenses(); }, []);

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1> Expense Tracker</h1>
      <form onSubmit={addExpense}>
        <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Title" />
        <input value={amount} onChange={(e) => setAmount(e.target.value)} placeholder="Amount" type="number" />
        <button>Add</button>
      </form>
      <ul>
        {expenses.map(e => (
          <li key={e.id}>{e.title} — ₹{e.amount}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;
