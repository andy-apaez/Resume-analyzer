export default function ResultsDisplay({ skills }) {
  return (
    <div>
      <h2>Detected Skills:</h2>
      <ul>
        {skills.map((skill, i) => (
          <li key={i}>{skill}</li>
        ))}
      </ul>
    </div>
  );
}