const API = "http://127.0.0.1:8000/api";

async function loadJobs() {
  let res = await fetch(`${API}/jobs`);
  let jobs = await res.json();
  let select = document.getElementById("jobSelect");
  jobs.forEach(j => {
    let opt = document.createElement("option");
    opt.value = j.position;
    opt.innerText = j.position;
    select.appendChild(opt);
  });
}

async function loadQuestions() {
  let res = await fetch(`${API}/questions`);
  let data = await res.json();
  let div = document.getElementById("questions");

  data.forEach(skill => {
    let fieldset = document.createElement("fieldset");
    let legend = document.createElement("legend");
    legend.innerText = skill.skill;
    fieldset.appendChild(legend);

    skill.questions.forEach((q, idx) => {
      let label = document.createElement("label");
      label.innerText = q;
      let input = document.createElement("input");
      input.type = "number";
      input.min = 1;
      input.max = 5;
      input.value = 3;
      input.name = skill.skill;
      fieldset.appendChild(label);
      fieldset.appendChild(input);
      fieldset.appendChild(document.createElement("br"));
    });
    div.appendChild(fieldset);
  });
}

async function submitSurvey() {
  let job = document.getElementById("jobSelect").value;
  let inputs = document.querySelectorAll("#questions input");
  let answers = {};

  inputs.forEach(inp => {
    if (!answers[inp.name]) answers[inp.name] = [];
    answers[inp.name].push(parseInt(inp.value));
  });

  // Tính trung bình cho từng kỹ năng
  Object.keys(answers).forEach(skill => {
    let arr = answers[skill];
    answers[skill] = arr.reduce((a, b) => a + b, 0) / arr.length;
  });

  let res = await fetch(`${API}/compute`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ job, answers })
  });

  let result = await res.json();
  let ul = document.getElementById("results");
  ul.innerHTML = "";
  result.recommend_top.forEach(r => {
    let li = document.createElement("li");
    li.innerText = `${r[0]} (score: ${r[1]})`;
    ul.appendChild(li);
  });
}

loadJobs();
loadQuestions();
