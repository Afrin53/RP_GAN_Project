export default function HistoryPanel({ history }) {
  return (
    <div className="bg-white p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-6">
        Recent Predictions
      </h2>

      {history.length === 0 ? (
        <p className="text-gray-500">No predictions yet</p>
      ) : (
        <ul className="space-y-2">
          {history.map((item, index) => (
            <li
              key={index}
              className="flex justify-between border-b pb-1 text-sm"
            >
              <span>{item.filename}</span>
              <span className="font-semibold">
                {item.prediction} ({item.confidence}%)
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
