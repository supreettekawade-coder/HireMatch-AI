let selectedRole = "recruiter";

function setRole(role) {
  selectedRole = role;
  const r = document.getElementById("recRole");
  const s = document.getElementById("seekRole");
  if (r && s) {
    r.classList.toggle("selected", role === "recruiter");
    s.classList.toggle("selected", role === "seeker");
  }
}

function login(event) {
  event.preventDefault();
  window.location.href = selectedRole === "recruiter" ? "recruiter.html" : "jobseeker.html";
}

function saveJob(event) {
  event.preventDefault();

  const job = {
    title: document.getElementById("jobTitle").value.trim(),
    experience: document.getElementById("jobExperience").value,
    education: document.getElementById("jobEducation").value,
    skills: document.getElementById("jobSkills").value
      .split(",")
      .map(skill => skill.trim())
      .filter(skill => skill.length > 0),
    description: document.getElementById("jobDescription").value.trim()
  };

  localStorage.setItem("recruiterJob", JSON.stringify(job));

  alert("Job details saved successfully!");
  window.location.href = "upload-resumes.html";
}

function showFiles() {
  const input = document.getElementById("resumeFiles");
  const list = document.getElementById("fileList");
  if (!input || !list) return;
  list.innerHTML = "";
  Array.from(input.files).forEach(file => {
    const item = document.createElement("div");
    item.className = "file-item";
    item.innerHTML = "📄 <b>" + file.name + "</b> — " + (file.size / 1024).toFixed(1) + " KB";
    list.appendChild(item);
  });
}



async function screenCandidates() {
    const fileInput = document.getElementById("resumeFiles");
    const files = fileInput.files;

    if (!files || files.length === 0) {
        alert("Please upload at least one PDF resume.");
        return;
    }

    const job = JSON.parse(localStorage.getItem("recruiterJob"));

    if (!job) {
        alert("Please create and save a job first.");
        return;
    }

    const formData = new FormData();

    formData.append("job_title", job.title || "");
    formData.append("experience", job.experience || "");
    formData.append("education", job.education || "");
    formData.append("skills", Array.isArray(job.skills)
        ? job.skills.join(", ")
        : job.skills || "");
    formData.append("description", job.description || "");

    for (const file of files) {
        formData.append("resumes", file);
    }

    const button = document.querySelector(
        'button[onclick="screenCandidates()"]'
    );

    if (button) {
        button.disabled = true;
        button.textContent = "Screening...";
    }

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/screen-candidates",
            {
                method: "POST",
                body: formData
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Resume screening failed.");
        }

        localStorage.setItem(
            "recruiterCandidates",
            JSON.stringify(result.candidates)
        );

        localStorage.setItem(
            "screenedJobTitle",
            result.job_title
        );

        window.location.href = "candidates.html";

    } catch (error) {
        console.error("Screening error:", error);
        alert("Could not screen resumes: " + error.message);

        if (button) {
            button.disabled = false;
            button.textContent = "Screen Candidates →";
        }
    }
}



async function findMatches() {
  const skillsInput = document.getElementById("candidateSkills").value;
  const profileInput = document.getElementById("candidateProfile").value;
  const status = document.getElementById("matchStatus");
  const recommendations = document.getElementById("jobRecommendations");

  const candidateSkills = skillsInput
    .split(",")
    .map(skill => skill.trim())
    .filter(skill => skill.length > 0);

  if (candidateSkills.length === 0 || profileInput.trim() === "") {
    status.textContent = "Please enter your skills and profile description.";
    return;
  }

  status.textContent = "Finding your job matches...";
  recommendations.innerHTML = "";

  try {
    const response = await fetch("http://127.0.0.1:8000/match", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        candidate_skills: candidateSkills,
        candidate_profile: profileInput
      })
    });

    if (!response.ok) {
      throw new Error("API request failed");
    }

    const data = await response.json();

    
localStorage.setItem("candidateSkills", JSON.stringify(candidateSkills));
localStorage.setItem("jobRecommendations", JSON.stringify(data.job_recommendations));
localStorage.setItem("candidateProfile", profileInput);


    status.textContent = "Here are your recommended jobs:";

    data.job_recommendations.forEach(job => {
      const jobCard = document.createElement("div");
      jobCard.className = "job";

      const matchingSkills = job.matching_skills.length
        ? job.matching_skills.join(", ")
        : "None";

      const missingSkills = job.missing_skills.length
        ? job.missing_skills.join(", ")
        : "None";

      
jobCard.innerHTML = `
  <div>
    <h3>${job.title}</h3>
    <p>Matching skills: ${matchingSkills}</p>
    <small>Missing skills: ${missingSkills}</small>
    <p><small>Text similarity: ${job.text_similarity}%</small></p>
  </div>
  <strong>
    ${job.combined_score}%
    <small>Match Score</small>
  </strong>
`;


      recommendations.appendChild(jobCard);
    });
  } catch (error) {
    status.textContent =
      "Could not connect to the backend. Make sure FastAPI is running.";
    console.error(error);
  }
}


function loadJobOptions() {
  const jobSelect = document.getElementById("jobSelect");
  const skillGapStatus = document.getElementById("skillGapStatus");

  if (!jobSelect || !skillGapStatus) return;

  const jobs = JSON.parse(
    localStorage.getItem("jobRecommendations") || "[]"
  );

  if (jobs.length === 0) {
    skillGapStatus.textContent =
      "No job recommendations found. Please return to the dashboard and find your matches first.";
    return;
  }

  skillGapStatus.textContent = "";

  jobs.forEach((job, index) => {
    const option = document.createElement("option");
    option.value = index;
    option.textContent = job.title;
    jobSelect.appendChild(option);
  });
}

function showSkillGap() {
  const jobSelect = document.getElementById("jobSelect");
  const selectedIndex = jobSelect.value;

  if (selectedIndex === "") return;

  const jobs = JSON.parse(localStorage.getItem("jobRecommendations") || "[]");
  const candidateSkills = JSON.parse(localStorage.getItem("candidateSkills") || "[]");

  const selectedJob = jobs[selectedIndex];

  if (!selectedJob) return;

  const matchedSkills = selectedJob.matching_skills;
  const missingSkills = selectedJob.missing_skills;

  const actionsList = document.getElementById("recommendedActions");

actionsList.innerHTML = "";

if (missingSkills.length === 0) {
  actionsList.innerHTML = `
    <li>
      <b>Great job!</b>
      <small>You already have all the skills listed for this role.</small>
    </li>
  `;
} else {
  missingSkills.forEach(skill => {
    const item = document.createElement("li");

    item.innerHTML = `
      <b>Learn ${skill}</b>
      <small>Practice ${skill} and build a small project to improve your skills.</small>
    `;

    actionsList.appendChild(item);
  });
}

  const comparison = document.querySelector(".two-panels .panel");
  comparison.innerHTML = "<h2>Skill Comparison</h2>";

  matchedSkills.forEach(skill => {
    comparison.innerHTML += `
      <div class="skill">
        <b class="yes">✓</b>
        <strong>${skill}</strong>
        <span>Matched</span>
      </div>
    `;
  });

  missingSkills.forEach(skill => {
    comparison.innerHTML += `
      <div class="skill">
        <b class="no">!</b>
        <strong>${skill}</strong>
        <span class="missing">Needs improvement</span>
      </div>
    `;
  });
}

document.addEventListener("DOMContentLoaded", loadJobOptions);
