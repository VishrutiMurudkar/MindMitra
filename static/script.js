/* CHART FIX: destroy an old chart on a canvas before drawing a new one */
function resetCanvas(ctx) {
    const old = Chart.getChart(ctx.canvas)
    if (old) old.destroy()
    return ctx
}

let typingStart = 0

/* LOGIN SYSTEM  */

function signup(){

let username = document.getElementById("username").value;
let password = document.getElementById("password").value;

fetch("/signup",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({username,password})
})
.then(res=>res.json())
.then(data=>{
document.getElementById("loginStatus").innerHTML=data.message;
});
}


function login(){

let username = document.getElementById("username").value;
let password = document.getElementById("password").value;

fetch("/login",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({username,password})
})
.then(res=>res.json())
.then(data=>{
document.getElementById("loginStatus").innerHTML=data.message;
});
}



/* DARK MODE */

function toggleDarkMode(){
document.body.classList.toggle("dark-mode");
}


/* CHAT SYSTEM*/

function sendMessage(){

let input = document.getElementById("message");
let message = input.value.trim();
if(message === "") return;
let chatbox = document.getElementById("chatbox");

/* USER MESSAGE */

let userMsg = document.createElement("div");
userMsg.className = "chat-message user-message";
userMsg.innerText = message;

chatbox.appendChild(userMsg);

input.value = "";


/* TYPING INDICATOR */

let typing = document.createElement("div");
typing.className = "typing";
typing.id = "typing";
    typing.innerHTML = `
<div class="typing-animation">
<span></span>
<span></span>
<span></span>
</div>
`;

chatbox.appendChild(typing);

chatbox.scrollTop = chatbox.scrollHeight;


/* SEND MESSAGE */

    let language = document.getElementById("language").value;

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message,
            language: language
        })
    })
.then(res=>res.json())
.then(data=>{

let typingElement = document.getElementById("typing");
if(typingElement) typingElement.remove();


/* BOT MESSAGE */
    let botMsg = document.createElement("div");
    botMsg.className = "chat-message bot-message";

    botMsg.innerHTML = `
<div class="ai-card">

<div class="ai-header">
MindMitra AI • Emotion: ${data.emotion}
</div>

<div class="ai-text">
<p>${data.response}</p>

${data.technique ? `
<div class="ai-section">
<b>🌿 Coping Technique</b>
<p>${data.technique}</p>
</div>
` : ""}

${data.recovery_plan ? `
<div class="ai-section">
<b>🧠 Recovery Plan</b>
<p>${typeof data.recovery_plan === 'string'
    ? data.recovery_plan
    : Array.isArray(data.recovery_plan)
        ? data.recovery_plan.map(s => '• ' + s).join('<br>')
        : Object.entries(data.recovery_plan).map(([k,v]) =>
            '<b>' + k.replace(/_/g,' ').replace(/\w/g,c=>c.toUpperCase()) + ':</b> ' +
            (Array.isArray(v) ? v.join(', ') : v)
          ).join('<br>')
}</p>
</div>
` : ""}
</div>

<div class="ai-actions">
<button onclick="quickMood('I want a breathing exercise')">Breathing</button>
<button onclick="quickMood('Give me focus tips')">Focus</button>
<button onclick="quickMood('I want to talk more')">Talk</button>
</div>

</div>
`;

chatbox.appendChild(botMsg);


    updateEmotionOrb(data.emotion)
    updateAvatarEmotion(data.emotion)


    if (data.therapy) {

        let therapyDiv = document.createElement("div")
        therapyDiv.className = "therapy-card"

        let html = "<h4>" + data.therapy.title + "</h4>"

        if (Array.isArray(data.therapy.steps)) {
            data.therapy.steps.forEach(function (step) {
                html += "<p>• " + step + "</p>"
            })
        } else if (typeof data.therapy === "string") {
            html = "<p>" + data.therapy + "</p>"
        }

        therapyDiv.innerHTML = html
        chatbox.appendChild(therapyDiv)
    }

    let panel = document.getElementById("reliefPanel")

    if (panel && (data.emotion === "stress" || data.emotion === "anxiety")) {
        panel.style.display = "block"
    }


    if (panel && data.response && data.response.includes("breathing exercise")) {
        document.getElementById("reliefPanel").style.display = "block"
    }


    /*micro solutions*/

    if (data.micro_solutions) {

        let solutionBox = document.createElement("div")

        solutionBox.className = "solution-box"
        solutionBox.innerHTML = "<b>Quick Relief Options</b>"


        data.micro_solutions.forEach(function (s) {
            
            if (s.includes("http")) {

                let parts = s.split("http")

                solutionBox.innerHTML += `<p>• ${parts[0]} <a href="http${parts[1]}" target="_blank">Watch</a></p>`

            } else {

                solutionBox.innerHTML += "<p>• " + s + "</p>"
            }
        })
        chatbox.appendChild(solutionBox)
    }


    if (data.music) {

        let musicBox = document.createElement("div")

        musicBox.className = "solution-box"

        musicBox.innerHTML = "<b>Music Therapy</b>"

        (Array.isArray(data.music) ? data.music : []).forEach(function (link, idx) {

            musicBox.innerHTML += `
<p>
<a href="${link}" target="_blank" rel="noopener noreferrer">🎧 Calming Track ${idx + 1}</a>
</p>
`

        })

        chatbox.appendChild(musicBox)
    }

/* EMOTION METER */

if(data.emotion){
updateAvatarMeter(data.emotion);
}


/* RECOMMENDATIONS */

if(data.recommendations){

data.recommendations.forEach(function(r){

let sug = document.createElement("div");
sug.className = "suggestions";
sug.innerText = "• " + r;

chatbox.appendChild(sug);
});
}
chatbox.scrollTop = chatbox.scrollHeight;
});
}



/* ENTER KEY SEND */

document.addEventListener("DOMContentLoaded", function(){

let input = document.getElementById("message");

if(input){
input.addEventListener("keypress",function(e){
if(e.key === "Enter"){
sendMessage();
}
});
}
});



/* CHAT REACTIONS */

function react(element){

element.style.transform="scale(1.3)";
element.style.opacity="0.7";
}



/* VOICE INPUT */

function startVoice(){

const recognition = new(window.SpeechRecognition || window.webkitSpeechRecognition)();
recognition.lang = "en-US";
recognition.onresult = function(event){
let voiceText = event.results[0][0].transcript;

document.getElementById("message").value = voiceText;

sendMessage();
};
recognition.start();
}



/*JOURNAL  */

function saveJournal(){

let entry = document.getElementById("journalEntry").value;

fetch("/journal",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({entry})
})
.then(res=>res.json())
.then(data=>{

document.getElementById("journalResponse").innerHTML=
"<p>Your emotion from this entry: <b>"+data.emotion+"</b></p>";
});
}



/*WELLNESS REPORT */

function getWellnessReport(){

fetch("/wellness_report")
.then(res=>res.json())
.then(data=>{

let result = document.getElementById("reportResult");

result.innerHTML = `
<h3>Mind Wellness Summary</h3>

<p><b>Mood Score:</b> ${data.score} / 10</p>
<p><b>Most common emotion:</b> ${data.most_common}</p>

<p><b>Stress:</b> ${data.summary.stress}</p>
<p><b>Anxiety:</b> ${data.summary.anxiety}</p>
<p><b>Sadness:</b> ${data.summary.sadness}</p>
<p><b>Happiness:</b> ${data.summary.happiness}</p>

<p><b>Suggestion:</b> ${data.suggestion}</p>
<p><b>AI Insight:</b> ${data.insight}</p>
`;
});
}



/* DAILY CHECK-IN  */

function saveMood(mood) {

    fetch("/daily_checkin", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({ mood: mood })

    })

        .then(res => res.json())

        .then(data => {

            alert(
                "Daily Habit:\n" + data.habit +
                "\n\n🔥 Current Streak: " + data.streak + " days"
            )

        })

}


/*  EMOTION PATTERNS */

function getEmotionPatterns(){

fetch("/emotion_patterns")
.then(res=>res.json())
.then(data=>{

let result = document.getElementById("patternResult");
result.innerHTML="<h3>AI Emotional Insights</h3>";
data.patterns.forEach(function(p){
result.innerHTML += "<p>• "+p+"</p>";
});
});
}



/*  SECTION NAVIGATION*/

function showSection(section) {

    document.querySelectorAll(".section").forEach(function (s) {
        s.style.display = "none"
    })
    document.getElementById(section).style.display = "block"

    if (section == "analytics") {
        loadEmotionRadar()
        loadEmotionTrend()
    }
}


/* QUICK MOOD  */

function quickMood(text){
document.getElementById("message").value=text;
sendMessage();
}



/*  BREATHING  */

function startBreathing(){
document.getElementById("breathingModal").style.display="flex";
}
function closeBreathing(){
document.getElementById("breathingModal").style.display="none";
}



/*  AVATAR BUTTON */

function openChat(){
showSection("chat");
document.getElementById("message").focus();
}



/* EMOTION METER */

function updateEmotionMeter(emotion){
let stress=0,anxiety=0,sadness=0,happiness=0;

if(emotion==="stress") stress=80;
if(emotion==="anxiety") anxiety=80;
if(emotion==="sadness") sadness=80;
if(emotion==="happiness") happiness=80;

["stress","anxiety","sadness","happiness"].forEach(function(k){
    var el = document.getElementById(k + "Bar");
    if (el) el.style.width = ({stress:stress,anxiety:anxiety,sadness:sadness,happiness:happiness}[k]) + "%";
});
}



/* GROWTH DASHBOARD */

function loadGrowth(){
fetch("/growth_dashboard")
.then(res=>res.json())
.then(data=>{

let result=document.getElementById("growthResult");

result.innerHTML=`
<h3>Mental Stability Score: ${data.score}%</h3>

<p><b>Stress:</b> ${data.summary.stress}</p>
<p><b>Anxiety:</b> ${data.summary.anxiety}</p>
<p><b>Sadness:</b> ${data.summary.sadness}</p>
<p><b>Happiness:</b> ${data.summary.happiness}</p>

<p><b>AI Insight:</b> ${data.insight}</p>

<p><b>Trend Prediction:</b> ${data.trend}</p>

<p><b>Emotional Profile:</b> ${data.profile}</p>

<p><b>Emotion Drift:</b> ${data.drift}</p>

`;
});
}



/* MOOD METER */
function loadMoodMeter(){

fetch("/wellness_report")
.then(res=>res.json())
.then(data=>{

let meter=document.getElementById("moodMeter");

let h=data.summary.happiness;
let s=data.summary.stress;
let a=data.summary.anxiety;
let sd=data.summary.sadness;

meter.innerHTML=`

<div class="meter-item">
😊 Happiness
<div class="bar"><div class="fill" style="width:${h*10}%"></div></div>
</div>

<div class="meter-item">
😟 Stress
<div class="bar"><div class="fill stress" style="width:${s*10}%"></div></div>
</div>

<div class="meter-item">
😰 Anxiety
<div class="bar"><div class="fill anxiety" style="width:${a*10}%"></div></div>
</div>

<div class="meter-item">
😔 Sadness
<div class="bar"><div class="fill sadness" style="width:${sd*10}%"></div></div>
</div>
`;
});
}



/*  EMOTION TIMELINE */

function loadEmotionTimeline(){
fetch("/mood_history")
.then(res=>res.json())
.then(data=>{

let emotions=data.emotions;
let timeline=document.getElementById("emotionTimeline");
timeline.innerHTML="";
emotions.forEach(function(e){

let emoji="😐";

if(e==="happiness") emoji="😊";
if(e==="sadness") emoji="😔";
if(e==="stress") emoji="😟";
if(e==="anxiety") emoji="😰";
if(e==="anger") emoji="😡";

let cell=document.createElement("span");
cell.className="timeline-cell";
cell.innerText=emoji;
timeline.appendChild(cell);
});
});
}



/* AI INSIGHTS */

function loadAIInsights(){

fetch("/wellness_report")
.then(res=>res.json())
.then(data=>{

let insights = document.getElementById("AnalyticsInsights") || document.getElementById("aiInsights");
let patterns=[];

if(data.summary.stress>data.summary.happiness){
patterns.push("You seem to experience stress frequently.");
}
if(data.summary.sadness>3){
patterns.push("You may be going through a difficult emotional period.");
}
if(data.summary.happiness>data.summary.stress){
patterns.push("Your emotional balance is generally positive.");
}
patterns.push("Regular journaling may help improve emotional clarity.");
insights.innerHTML="<h3>AI Observations</h3>";
patterns.forEach(function(p){
insights.innerHTML+="<p>• "+p+"</p>";
});
});
}


function loadAnalytics() {

    fetch("/wellness_report")
        .then(res => res.json())
        .then(data => {

            let panel = document.getElementById("analyticsPanel")

            let score = data.score
            let emotion = data.most_common
            let insight = data.insight

            let level = "Stable"

            if (score < 4) {level = "Needs Attention"}
            else if (score < 7) {level = "Moderate"}
            else {level = "Healthy"}

            panel.innerHTML = `

<div class="analytics-card">

<h3>Mental Stability Score</h3>
<div class="score">${score}/10</div>
<p>Status: ${level}</p>

</div>

<div class="analytics-card">

<h3>Dominant Emotion</h3>
<p>${emotion}</p>

</div>

<div class="analytics-card">

<h3>AI Observation</h3>
<p>${insight}</p>

</div>

`
        })
}

function updateAvatarMood(emotion) {

    let mood = document.getElementById("avatarMood")

    if (!mood) return

    if (emotion === "stress") {
        mood.innerText = "Take a breath 🌿"}

    else if (emotion === "sadness") {
        mood.innerText = "I'm here for you 💙"}

    else if (emotion === "anxiety") {
        mood.innerText = "Let's slow down together 🌿"}

    else if (emotion === "happiness") {
        mood.innerText = "Glad you're feeling good 😊"}

    else {
        mood.innerText = "Tell me how you're feeling"}
}


function loadProfile() {

    fetch("/emotion_profile")
        .then(res => res.json())
        .then(data => {

            let result = document.getElementById("profileResult")

            result.innerHTML = `
<h3>Personal Emotional Analysis</h3>

<p><b>Most Common Emotion:</b> ${data.most_common}</p>

<p><b>Emotional Stability:</b> ${data.stability}%</p>

<p><b>AI Prediction:</b> ${data.prediction}</p>
`
        })
}


function loadForecast() {

    fetch("/emotion_forecast")

        .then(res => res.json())

        .then(data => {

            let result = document.getElementById("forecastResult")

            result.innerHTML = `
<h3>Predicted Next Emotion</h3>
<p><b>${data.prediction}</b></p>
`

        })

}  



function loadEmotionTrend() {

    fetch("/mood_history")
        .then(res => res.json())
        .then(data => {

            let emotions = data.emotions
            let timestamps = data.timestamps

            let values = []

            emotions.forEach(function (e) {

                if (e == "happiness") values.push(5)
                else if (e == "neutral") values.push(3)
                else if (e == "stress") values.push(2)
                else if (e == "anxiety") values.push(2)
                else if (e == "sadness") values.push(1)
                else if (e == "anger") values.push(1)
                else values.push(3)

            })

            let ctx = document.getElementById("emotionTrend").getContext("2d")

            new Chart(resetCanvas(ctx), {
                type: "line",
                data: {
                    labels: timestamps,
                    datasets: [{
                        label: "Emotion Trend",
                        data: values,
                        borderWidth: 2
                    }]
                }
            })
        })
}

function loadEmotionCalendar() {

    fetch("/mood_history")
        .then(res => res.json())
        .then(data => {

            let emotions = data.emotions

            let calendar = document.getElementById("emotionCalendar")

            calendar.innerHTML = ""

            emotions.slice(-28).forEach(function (e) {

                let emoji = "😐"

                if (e == "happiness") emoji = "😊"
                if (e == "sadness") emoji = "😔"
                if (e == "stress") emoji = "😟"
                if (e == "anxiety") emoji = "😰"
                if (e == "anger") emoji = "😡"

                let cell = document.createElement("span")

                cell.className = "timeline-cell"

                cell.innerText = emoji

                calendar.appendChild(cell)

            })

        })
}


function loadEmotionRadar() {

    fetch("/wellness_report")

        .then(res => res.json())

        .then(data => {

            let ctx = (document.getElementById("EmotionRadar") || document.getElementById("emotionRadar")).getContext("2d")

            let summary = data.summary

            let radarData = [
                summary.stress,
                summary.anxiety,
                summary.sadness,
                summary.happiness,
                summary.anger
            ]

            new Chart(resetCanvas(ctx), {

                type: "radar",

                data: {
                    labels: ["Stress", "Anxiety", "Sadness", "Happiness", "Anger"],

                    datasets: [{
                        label: "Emotional State",
                        data: radarData,
                        borderWidth: 2
                    }]
                },

                options: {
                    scales: {
                        r: {
                            beginAtZero: true
                        }
                    }
                }

            })

        })

}



function loadAIInsights() {

    fetch("/growth_dashboard")
        .then(res => res.json())
        .then(data => {

            let insights = document.getElementById("AnalyticsInsights") || document.getElementById("aiInsights")

            insights.innerHTML = `

<p><b>Stability Score:</b> ${data.score}%</p>

<p>${data.insight}</p>

`
        })
}



function loadRiskMonitor() {
    fetch("/growth_dashboard")

        .then(res => res.json())

        .then(data => {

            let risk = "Low"

            if (data.score < 40) risk = "High"
            else if (data.score < 70) risk = "Moderate"

            document.getElementById("riskLevel").innerText =
                "Risk Level: " + risk

            document.getElementById("riskTrend").innerText =
                data.insight
        })
}


function loadEmotionProfile() {

    fetch("/emotion_profile")

        .then(res => res.json())

        .then(data => {

            let profile = document.getElementById("emotionProfile")

            profile.innerHTML = `

<p><b>Dominant Emotion:</b> ${data.dominant}</p>

<p><b>Stability:</b> ${data.stability}</p>

<p><b>Behavior Pattern:</b> ${data.pattern}</p>

`

        })
}


function loadTriggers() {

    fetch("/emotion_patterns")

        .then(res => res.json())

        .then(data => {

            let container = document.getElementById("triggerMap")

            container.innerHTML = ""

            data.patterns.forEach(function (p) {

                container.innerHTML += "<p>• " + p + "</p>"
            })
        })
}




function setMode(mode) {

    fetch("/set_mode", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ mode: mode })
    })

        .then(res => res.json())
        .then(data => {
            alert("AI Mode changed to: " + mode)
        })
}



function updateAvatarMeter(emotion) {
updateEmotionMeter(emotion)
}


setInterval(loadStability, 60000)
function loadStability() {

    fetch("/emotional_stability")

        .then(res => res.json())

        .then(data => {

            let result = document.getElementById("aiInsights")

            result.innerHTML = `
<h3>Emotional Stability</h3>

<p><b>Score:</b> ${data.score}%</p>

<p><b>Trend:</b> ${data.trend}</p>

<p><b>Risk Level:</b> ${data.risk}</p>
`
        })
}


let dashboardChart = null

function loadDashboard() {

    fetch("/wellness_report")

        .then(res => res.json())

        .then(data => {

            let summary = data.summary

            let ctx = document.getElementById("dashboardRadar").getContext("2d")

            // destroy previous chart if exists
            if (dashboardChart) {
                dashboardChart.destroy()
            }

            dashboardChart = new Chart(resetCanvas(ctx), {

                type: "radar",

                data: {
                    labels: ["Stress", "Anxiety", "Sadness", "Happiness", "Anger"],

                    datasets: [{
                        label: "Emotional State",
                        data: [
                            summary.stress,
                            summary.anxiety,
                            summary.sadness,
                            summary.happiness,
                            summary.anger
                        ],
                        borderWidth: 2
                    }]
                }

            })

            document.getElementById("dashboardInsights").innerHTML = `
<p><b>Most Common Emotion:</b> ${data.most_common}</p>
<p><b>AI Insight:</b> ${data.insight}</p>
`

            document.getElementById("dashboardStability").innerHTML = `
<p><b>Stability Score:</b> ${data.score}/10</p>
<p>${data.suggestion}</p>
`

        })
    loadEmotionDrift()
    loadTriggerHeatmap()
}


function recordVoiceEmotion() {

    navigator.mediaDevices.getUserMedia({ audio: true })

        .then(stream => {

            let recorder = new MediaRecorder(stream)

            let chunks = []

            recorder.ondataavailable = e => chunks.push(e.data)

            recorder.onstop = e => {

                let blob = new Blob(chunks)

                let formData = new FormData()

                formData.append("audio", blob)

                fetch("/voice_emotion", {
                    method: "POST",
                    body: formData
                })
                    .then(res => res.json())
                    .then(data => {

                        alert("Detected voice emotion: " + data.emotion)

                    })
            }

            recorder.start()

            setTimeout(() => recorder.stop(), 3000)

        })

}

function loadHabit() {

    fetch("/habit_streak")

        .then(res => res.json())
        .then(data => {

            let result = document.getElementById("habitResult")

            result.innerHTML = `
<h3>🔥 ${data.streak} Day Emotional Balance Streak</h3>

<p>Today's Habit:</p>

<p>${data.habit}</p>
`
        })
}

function updateEmotionOrb(emotion) {

    let orb = document.getElementById("emotionOrb")
    let label = document.getElementById("orbEmotionLabel")

    if (!orb) return

    if (emotion === "stress") {
        orb.style.background = "#ef4444"
        orb.style.boxShadow = "0 0 35px #ef4444"
        label.innerText = "Stress detected"
    }

    else if (emotion === "anxiety") {
        orb.style.background = "#f97316"
        orb.style.boxShadow = "0 0 35px #f97316"
        label.innerText = "Anxiety detected"
    }

    else if (emotion === "sadness") {
        orb.style.background = "#3b82f6"
        orb.style.boxShadow = "0 0 35px #3b82f6"
        label.innerText = "Sadness detected"
    }

    else if (emotion === "happiness") {
        orb.style.background = "#22c55e"
        orb.style.boxShadow = "0 0 35px #22c55e"
        label.innerText = "Positive mood"
    }

    else if (emotion === "anger") {
        orb.style.background = "#dc2626"
        orb.style.boxShadow = "0 0 35px #dc2626"
        label.innerText = "Anger detected"
    }

    else {
        orb.style.background = "#94a3b8"
        orb.style.boxShadow = "0 0 25px #94a3b8"
        label.innerText = "Neutral emotional state"
    }
}

function quickReset() {
    alert("Close your eyes, breathe slowly, and relax your shoulders for 30 seconds.")
}


function playCalmVideo() {
    window.open("https://www.youtube.com/watch?v=inpok4MKVLM", "_blank")
}

function loadRisk() {

    fetch("/emotional_risk")

        .then(res => res.json())

        .then(data => {

            document.getElementById("riskLevel").innerText = data.risk

        })

}


function downloadReport() {
    window.location.href = "/download_report";
}

document.addEventListener("DOMContentLoaded", function () {
    loadStability()
})



function loadHeatmap() {

    fetch("/emotion_heatmap")

        .then(res => res.json())

        .then(data => {

            document.getElementById("emotionAlert").innerText =
                data.heatmap

        })
}


function loadPersonality() {

    fetch("/emotional_personality")

        .then(res => res.json())

        .then(data => {

            document.getElementById("personalityInsight").innerText =
                data.profile

        })
}


function loadGrowthScore() {

    fetch("/emotional_growth")

        .then(res => res.json())

        .then(data => {

            document.getElementById("growthScore").innerText =
                "Growth Score: " + data.score + "%"

            document.getElementById("growthInsight").innerText =
                data.insight

        })
}


function postCommunity() {

    let msg = document.getElementById("communityMessage").value

    fetch("/community_post", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
        .then(res => res.json())
        .then(data => {
            alert("Shared with community")
        })
}


function loadCommunity() {

    fetch("/community_feed")
        .then(res => res.json())
        .then(data => {

            let feed = document.getElementById("communityFeed")

            feed.innerHTML = ""

            data.posts.forEach(function (p) {

                feed.innerHTML += "<p>• " + p + "</p>"

            })

        })
}



function detectFaceEmotion() {

    let file = document.getElementById("faceInput").files[0]

    let formData = new FormData()

    formData.append("image", file)

    fetch("/face_emotion", {
        method: "POST",
        body: formData
    })
        .then(res => res.json())
        .then(data => {

            alert("Detected emotion: " + data.emotion)

            quickMood("I feel " + data.emotion)

        })
}

function startCamera() {

    let video = document.getElementById("camera")

    navigator.mediaDevices.getUserMedia({ video: true })

        .then(stream => {
            video.srcObject = stream
        })
}

window.onload=startCamera



function captureFace() {

    let video = document.getElementById("camera")
    let canvas = document.getElementById("snapshot")

    let ctx = canvas.getContext("2d")

    ctx.drawImage(video, 0, 0, 320, 240)

    canvas.toBlob(function (blob) {

        let formData = new FormData()

        formData.append("image", blob, "face.jpg")

        fetch("/face_emotion", {
            method: "POST",
            body: formData
        })

            .then(res => res.json())
            .then(data => {

                alert("Detected Emotion: " + data.emotion)

                quickMood("I feel " + data.emotion)

            })

    })

}

let trackingTimer = null

async function startEmotionTracking() {
    const statusEl = document.getElementById("liveEmotion");
    const video = document.getElementById("camera");
    if (trackingTimer) {
        clearInterval(trackingTimer);
        trackingTimer = null;
        if (video && video.srcObject) {
            video.srcObject.getTracks().forEach(t => t.stop());
            video.srcObject = null;
        }
        if (statusEl) statusEl.textContent = "Live scan stopped.";
        return;
    }
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        if (statusEl) statusEl.textContent = "Live camera not supported here—use Upload Photo instead.";
        return;
    }
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        if (video) video.srcObject = stream;
        if (statusEl) statusEl.textContent = "Scanning every 3s... (click Start Live Scan again to stop)";
        trackingTimer = setInterval(scanEmotion, 3000);
    } catch (err) {
        if (statusEl) statusEl.textContent = "Camera permission blocked—allow Camera in your browser address bar, or upload a photo instead.";
    }
}

function scanEmotion() {

    let video = document.getElementById("camera")
    let canvas = document.getElementById("snapshot")

    let ctx = canvas.getContext("2d")

    ctx.drawImage(video, 0, 0, 320, 240)

    canvas.toBlob(function (blob) {

        let formData = new FormData()

        formData.append("image", blob, "face.jpg")

        fetch("/face_emotion", {
            method: "POST",
            body: formData
        })

            .then(res => res.json())
            .then(data => {

                document.getElementById("liveEmotion").innerText =
                   "Live Emotion: " + (data.emotion || "no face found")

                if (data.emotion) updateEmotionOrb(data.emotion)

            })
    })
}



function loadEmotionDrift() {

    fetch("/mood_history")

        .then(res => res.json())

        .then(data => {

            let emotions = data.emotions

            let values = []

            emotions.forEach(function (e) {

                if (e == "happiness") values.push(5)
                else if (e == "neutral") values.push(3)
                else if (e == "stress") values.push(2)
                else if (e == "anxiety") values.push(2)
                else if (e == "sadness") values.push(1)
                else if (e == "anger") values.push(1)

            })

            let ctx = document.getElementById("driftChart").getContext("2d")

            new Chart(resetCanvas(ctx), {
                type: "line",

                data: {
                    labels: emotions.map((_, i) => i + 1),

                    datasets: [{
                        label: "Emotion Drift",
                        data: values,
                        borderWidth: 2
                    }]
                }

            })

        })
}


function loadReflection() {

    fetch("/ai_reflection")

        .then(res => res.json())

        .then(data => {

            document.getElementById("reflectionResult").innerHTML =

                "<p>" + data.reflection + "</p>"
        })
}


function loadTriggerHeatmap() {

    fetch("/trigger_analysis")

        .then(res => res.json())

        .then(data => {

            let t = data.triggers

            let ctx = document.getElementById("triggerChart").getContext("2d")

            new Chart(resetCanvas(ctx), {
                type: "bar",

                data: {
                    labels: ["Exam", "Work", "Family", "Relationship"],

                    datasets: [{
                        label: "Trigger Frequency",

                        data: [
                            t.exam,
                            t.work,
                            t.family,
                            t.relationship
                        ],

                        borderWidth: 2
                    }]
                }

            })

        })
}


function updateAvatarEmotion(emotion) {

    let avatar = document.getElementById("aiAvatar")
    let mood = document.getElementById("avatarMood")

    if (!avatar) return

    if (emotion === "happiness") {
        avatar.innerText = "😊"
        avatar.style.background = "#22c55e"
        mood.innerText = "Glad you're feeling good!"
    }

    else if (emotion === "stress") {
        avatar.innerText = "😟"
        avatar.style.background = "#ef4444"
        mood.innerText = "I sense some stress."
    }

    else if (emotion === "sadness") {
        avatar.innerText = "💙"
        avatar.style.background = "#3b82f6"
        mood.innerText = "I'm here for you."
    }

    else if (emotion === "anxiety") {
        avatar.innerText = "😰"
        avatar.style.background = "#f97316"
        mood.innerText = "Let's slow down together."
    }

    else {
        avatar.innerText = "🙂"
        avatar.style.background = "#94a3b8"
        mood.innerText = "Tell me how you're feeling."
    }
}

function startEmotionReplay() {

    fetch("/mood_history")

        .then(res => res.json())

        .then(data => {

            let emotions = data.emotions
            let container = document.getElementById("emotionReplay")

            container.innerHTML = ""

            let i = 0

            function showNext() {

                if (i >= emotions.length) return

                let e = emotions[i]

                let emoji = "😐"

                if (e === "happiness") emoji = "😊"
                if (e === "sadness") emoji = "😔"
                if (e === "stress") emoji = "😟"
                if (e === "anxiety") emoji = "😰"
                if (e === "anger") emoji = "😡"

                let step = document.createElement("p")

                step.innerText = "Step " + (i + 1) + " → " + emoji + " " + e

                container.appendChild(step)

                i++

                setTimeout(showNext, 1000)
            }
            showNext()
        })
}



function loadDailyReport() {

    fetch("/daily_report")

        .then(res => res.json())

        .then(data => {

            let report = document.getElementById("dailyReport")

            report.innerHTML = `

<p><b>Dominant Emotion:</b> ${data.dominant_emotion}</p>

<p><b>Emotional Stability Score:</b> ${data.score}</p>

<p><b>Trend:</b> ${data.trend}</p>

<p>Stress: ${data.stress}</p>
<p>Anxiety: ${data.anxiety}</p>
<p>Sadness: ${data.sadness}</p>
<p>Happiness: ${data.happiness}</p>

`

        })

}

/* SUPPORT & HELPLINES (/therapists) */
function loadTherapists() {
    const box = document.getElementById("therapistsList");
    if (!box) return;
    box.innerHTML = "<p class='muted'>Loading support resources...</p>";
    fetch("/therapists")
        .then(res => res.json())
        .then(data => {
            const list = Array.isArray(data) ? data : (data.therapists || []);
            if (!list.length) {
                box.innerHTML = "<p class='muted'>No resources found.</p>";
                return;
            }
            box.innerHTML = list.map(item => `
                <div class="dashboard-card">
                    <h3 style="margin-top:0;">${item.name}</h3>
                    <p class="muted small">${item.type || "Mental health support"}</p>
                    <p style="font-size:15px;font-weight:700;color:var(--accent-dark);margin:8px 0;">${item.contact}</p>
                </div>
            `).join("");
        })
        .catch(() => {
            box.innerHTML = "<p class='muted'>Could not load helplines. Tele-MANAS is always reachable at 14416.</p>";
        });
}

/* BUILT-IN CALM AMBIENT SOUND (Web Audio API, works offline) */
let _calmCtx = null, _calmOsc1 = null, _calmOsc2 = null, _calmGain = null, _calmPlaying = false;
function toggleCalmAudio() {
    const btn = document.getElementById("calmAudioBtn");
    if (_calmPlaying) {
        try {
            _calmOsc1 && _calmOsc1.stop();
            _calmOsc2 && _calmOsc2.stop();
            _calmCtx && _calmCtx.close();
        } catch (e) {}
        _calmCtx = null; _calmPlaying = false;
        if (btn) btn.textContent = "🔊 Play Calm Sound";
        return;
    }
    try {
        _calmCtx = new (window.AudioContext || window.webkitAudioContext)();
        _calmGain = _calmCtx.createGain();
        _calmGain.gain.value = 0.04;
        _calmGain.connect(_calmCtx.destination);
        _calmOsc1 = _calmCtx.createOscillator();
        _calmOsc2 = _calmCtx.createOscillator();
        _calmOsc1.type = "sine"; _calmOsc2.type = "sine";
        _calmOsc1.frequency.value = 174; // warm grounding tone
        _calmOsc2.frequency.value = 261.63;
        _calmOsc1.connect(_calmGain); _calmOsc2.connect(_calmGain);
        _calmOsc1.start(); _calmOsc2.start();
        _calmPlaying = true;
        if (btn) btn.textContent = "🔇 Stop Sound";
    } catch (e) {
        if (btn) btn.textContent = "Sound unavailable";
    }
}


/* QUICK-START CHIPS & SHAREABLE CALM CARD */
function quickStartChat(text) {
    const inp = document.getElementById("message");
    if (!inp) return;
    inp.value = text;
    if (typeof sendMessage === "function") sendMessage();
}

function copyCalmCard() {
    const msg = "Pause for 60 seconds: inhale 4s, hold 4s, exhale 4s, hold 4s. You don't have to carry everything at once. 🌿 — Shared via MindMitra";
    const done = () => {
        const pill = document.getElementById("typingSignalPill");
        if (pill) {
            const old = pill.textContent;
            pill.textContent = "💌 Calm Card copied — paste on WhatsApp to share!";
            setTimeout(() => { pill.textContent = old; }, 2800);
        }
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(msg).then(done).catch(done);
    } else {
        const ta = document.createElement("textarea");
        ta.value = msg; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); } catch (e) {}
        ta.remove(); done();
    }
}

/* LIVE TYPING SIGNAL PILL */
(function initTypingPill() {
    const inp = document.getElementById("message");
    const pill = document.getElementById("typingSignalPill");
    if (!inp || !pill) return;
    let start = null, keys = 0, bs = 0;
    inp.addEventListener("keydown", function (e) {
        if (!start) start = Date.now();
        keys++;
        if (e.key === "Backspace") bs++;
        const mins = Math.max(0.05, (Date.now() - start) / 60000);
        const cpm = Math.round(keys / mins);
        const pct = Math.round((bs / Math.max(1, keys)) * 100);
        const state = pct >= 18 || cpm > 320 ? "slightly rushed" : "steady";
        pill.textContent = `⌨️ Typing signal: ${state} · ${cpm} cpm · ${pct}% corrections`;
    });
    inp.addEventListener("blur", function () {
        if (!inp.value.trim()) {
            start = null; keys = 0; bs = 0;
            pill.textContent = "⌨️ Typing signal: waiting quietly...";
        }
    });
})();

/* BREATHING RESET TIMER */
let _rtInt = null, _rtSec = 60;
function startResetTimer(seconds) {
    clearInterval(_rtInt);
    _rtSec = seconds;
    const disp = document.getElementById("resetTimerDisplay");
    const fmt = s => String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
    if (disp) disp.textContent = fmt(_rtSec);
    _rtInt = setInterval(() => {
        _rtSec--;
        if (disp) disp.textContent = fmt(Math.max(0, _rtSec));
        if (_rtSec <= 0) {
            clearInterval(_rtInt);
            if (disp) disp.textContent = "Done — great pause 🌿";
        }
    }, 1000);
}


/* REAL-TIME TOAST, LIVE CLOCK, ENTER-TO-SEND & AUTO-REFRESH */
function mmToast(msg) {
    const t = document.getElementById("mmToast");
    if (!t) return;
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(t._timer);
    t._timer = setTimeout(() => t.classList.remove("show"), 2600);
}

// Replace intrusive alert() calls gently with in-page toast
window._origAlert = window.alert;
window.alert = function(msg) { mmToast(String(msg)); };

// Real-time clock & greeting
(function startLiveClock() {
    const el = document.getElementById("liveClockLabel");
    if (!el) return;
    const tick = () => {
        const now = new Date();
        el.textContent = now.toLocaleDateString("en-IN", { weekday: "short", day: "numeric", month: "short" }) +
            " · " + now.toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" });
    };
    tick();
    setInterval(tick, 30000);
})();

// Enter-to-send in Chat
(function bindEnterToSend() {
    const inp = document.getElementById("message");
    if (!inp) return;
    inp.addEventListener("keydown", function(e) {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            if (typeof sendMessage === "function") sendMessage();
        }
    });
})();

// Auto-refresh Community feed every 15s while visible
setInterval(function() {
    const comm = document.getElementById("community");
    if (comm && comm.style.display !== "none" && typeof loadCommunity === "function") {
        loadCommunity();
    }
}, 15000);


/* PWA SERVICE WORKER & INSTALL PROMPT */
if ("serviceWorker" in navigator) {
    window.addEventListener("load", () => {
        navigator.serviceWorker.register("/static/sw.js").catch(() => {});
    });
}
let _deferredInstall = null;
window.addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    _deferredInstall = e;
    const btn = document.getElementById("installAppBtn");
    if (btn) btn.style.display = "block";
});
async function installMindMitra() {
    if (!_deferredInstall) return;
    _deferredInstall.prompt();
    await _deferredInstall.userChoice;
    _deferredInstall = null;
    const btn = document.getElementById("installAppBtn");
    if (btn) btn.style.display = "none";
}

/* DAILY CHECK-IN REMINDER */
async function setDailyReminder() {
    const t = document.getElementById("reminderTime")?.value || "21:00";
    try { localStorage.setItem("mindmitra_reminder", t); } catch (e) {}
    if ("Notification" in window && Notification.permission !== "granted") {
        try { await Notification.requestPermission(); } catch (e) {}
    }
    if (typeof mmToast === "function") mmToast("Daily check-in reminder saved for " + t + " 🌿");
}
setInterval(() => {
    let saved = null;
    try { saved = localStorage.getItem("mindmitra_reminder"); } catch (e) {}
    if (!saved) return;
    const now = new Date();
    const hhmm = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
    if (hhmm === saved && now.getSeconds() < 30) {
        if ("Notification" in window && Notification.permission === "granted") {
            new Notification("MindMitra Check-in 🌿", { body: "How is your energy right now? Take 30 seconds to pause." });
        } else if (typeof mmToast === "function") {
            mmToast("Gentle check-in: how is your energy right now? 🌿");
        }
    }
}, 30000);

/* ABOUT & MODEL TRANSPARENCY (/api/model_info) */
function loadModelInfo() {
    const box = document.getElementById("modelInfoBox");
    if (!box) return;
    box.textContent = "Loading...";
    fetch("/api/model_info")
        .then(r => r.json())
        .then(d => {
            const parts = [];
            if (d.training_summary) {
                Object.entries(d.training_summary).forEach(([k, v]) => {
                    if (typeof v !== "object") parts.push("<b>" + k.replace(/_/g, " ") + ":</b> " + v);
                });
            }
            if (d.evaluation_results && d.evaluation_results.accuracy !== undefined) {
                parts.push("<b>Test accuracy:</b> " + Math.round(d.evaluation_results.accuracy * 100) + "%");
            }
            box.innerHTML = parts.length ? parts.join("<br>") : "Trained scikit-learn text emotion model active.";
        })
        .catch(() => { box.textContent = "Trained scikit-learn text emotion model active."; });
}


/* DELETE MY DATA (DPDP-friendly user control) */
function deleteMyData() {
    fetch("/api/delete_my_data", { method: "POST" })
        .then(r => r.json())
        .then(d => {
            try { localStorage.removeItem("mindmitra_reminder"); } catch (e) {}
            if (typeof mmToast === "function") mmToast(d.message || "Your data was cleared.");
        })
        .catch(() => {
            if (typeof mmToast === "function") mmToast("Could not clear data right now.");
        });
}
