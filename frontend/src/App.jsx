import { useState } from "react";
import UploadForm from "./components/UploadForm";
import ResultsDisplay from "./components/ResultsDisplay";

function App() {
  const [skills, setSkills] = useState([]);
  return (
    <div className="App">
      <h1>AI Resume Analyzer</h1>
      <UploadForm setSkills={setSkills} />
      {skills.length > 0 && <ResultsDisplay skills={skills} />}
    </div>
  );
}

export default App;