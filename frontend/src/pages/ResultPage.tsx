import { useLocation, useNavigate } from "react-router-dom";

function formatIndianPrice(price: number): string {
  if (price >= 1e7) return `₹ ${(price / 1e7).toFixed(2)} Cr`;
  if (price >= 1e5) return `₹ ${(price / 1e5).toFixed(2)} Lac`;
  return `₹ ${price.toLocaleString("en-IN")}`;
}

export default function ResultPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const price = (location.state as { price?: number } | null)?.price;

  if (price === undefined) {
    return (
      <main className="page">
        <p>No prediction found. Please submit the form first.</p>
        <button onClick={() => navigate("/")}>Back to form</button>
      </main>
    );
  }

  return (
    <main className="page">
      <h1>Estimated Price</h1>
      <p className="predicted-price">{formatIndianPrice(price)}</p>
      <button onClick={() => navigate("/")}>Predict another property</button>
    </main>
  );
}
