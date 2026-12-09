export default function RecordSort({ value, onChange }) {
  return (
    <label className="record-sort">
      <span>Sort by</span>
      <select
        aria-label="Sort records"
        value={value}
        onChange={(event) => onChange(event.target.value)}
      >
        <option value="date_added">Date added</option>
        <option value="title">Title</option>
        <option value="artist">Artist</option>
      </select>
    </label>
  );
}
