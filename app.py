
from flask import Flask, render_template_string, request, jsonify
import secrets
import string
import random
import re

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Tools Hub | Free Smart Tools</title>
<meta name="description" content="Discover free smart tools, generators and online utilities.">

<style>
*{margin:0;padding:0;box-sizing:border-box}
body{
background:#080610;color:white;
font-family:Arial,sans-serif;
}
header{
padding:22px 8%;
display:flex;justify-content:space-between;
align-items:center;border-bottom:1px solid #302040;
}
.logo{font-size:26px;font-weight:900;color:#c18aff}
nav a{color:#ddd;text-decoration:none;margin-left:20px}
.hero{text-align:center;padding:90px 20px 65px}
.hero h1{
font-size:clamp(40px,7vw,75px);
background:linear-gradient(90deg,#fff,#c17aff,#758aff);
-webkit-background-clip:text;color:transparent;
margin-bottom:20px;
}
.hero p{color:#aaa;line-height:1.7}
.search{max-width:550px;margin:30px auto}
input,textarea,select{
width:100%;padding:15px;margin-top:10px;
background:#171020;color:white;
border:1px solid #69449a;border-radius:10px;
font-size:15px;outline:none;
}
.section{padding:30px 8% 80px}
.section h2{font-size:30px;margin-bottom:25px}
.grid{
display:grid;
grid-template-columns:repeat(auto-fit,minmax(230px,1fr));
gap:20px;
}
.tool{
padding:25px;background:linear-gradient(145deg,#1b1129,#100c19);
border:1px solid #302040;border-radius:18px;
transition:.3s;
}
.tool:hover{
transform:translateY(-5px);
border-color:#a65cff;
box-shadow:0 10px 30px #8b35ff25;
}
.icon{font-size:35px;margin-bottom:18px}
.tool h3{margin-bottom:12px}
.tool p{color:#aaa;font-size:14px;line-height:1.6}
button{
background:linear-gradient(90deg,#8439d9,#5535bb);
border:0;color:white;padding:13px 20px;
border-radius:9px;cursor:pointer;
font-weight:bold;margin-top:15px;
}
button:hover{opacity:.85}
.tool button{width:100%}
.output{
margin-top:15px;padding:12px;
background:#090711;border-radius:9px;
color:#d9b5ff;overflow-wrap:anywhere;
}
footer{
padding:30px;text-align:center;
border-top:1px solid #302040;color:#888;
}
@media(max-width:600px){
header{padding:20px}
nav a{margin-left:10px;font-size:13px}
.section{padding:30px 20px 60px}
}
</style>
</head>
<body>

<header>
<div class="logo">✦ AI Tools Hub</div>
<nav>
<a href="/">Home</a>
<a href="#tools">Tools</a>
</nav>
</header>

<section class="hero">
<h1>Discover the Power of AI</h1>
<p>Your destination for free smart generators and powerful online tools.</p>
<div class="search">
<input id="search" placeholder="🔍 Search your favorite tools...">
</div>
</section>

<section class="section" id="tools">
<h2>⚡ Explore Our Tools</h2>
<div class="grid" id="grid">

<div class="tool">
<div class="icon">🔐</div>
<h3>Password Generator</h3>
<p>Create a random secure password.</p>
<button onclick="password()">Generate Password</button>
<div class="output" id="passout">Your password will appear here.</div>
</div>

<div class="tool">
<div class="icon">📝</div>
<h3>Word Counter</h3>
<p>Count words and characters instantly.</p>
<textarea id="wordtext" placeholder="Enter your text..."></textarea>
<button onclick="countWords()">Count Text</button>
<div class="output" id="wordout">Results will appear here.</div>
</div>

<div class="tool">
<div class="icon">🎮</div>
<h3>Stylish Name Generator</h3>
<p>Create creative gaming usernames.</p>
<input id="nameinput" placeholder="Enter your name">
<button onclick="stylish()">Generate Name</button>
<div class="output" id="nameout">Your stylish name will appear here.</div>
</div>

<div class="tool">
<div class="icon">👤</div>
<h3>Bio Generator</h3>
<p>Generate a simple social media bio.</p>
<input id="bioinput" placeholder="Your name or interest">
<button onclick="bio()">Generate Bio</button>
<div class="output" id="bioout">Your bio will appear here.</div>
</div>

<div class="tool">
<div class="icon">🎨</div>
<h3>Color Palette</h3>
<p>Generate random color combinations.</p>
<button onclick="colors()">Generate Colors</button>
<div class="output" id="colorout">Your colors will appear here.</div>
</div>

<div class="tool">
<div class="icon">✍️</div>
<h3>AI Prompt Builder</h3>
<p>Create a prompt template for AI tools.</p>
<input id="promptinput" placeholder="Example: Create a gaming logo">
<button onclick="promptBuilder()">Build Prompt</button>
<div class="output" id="promptout">Your prompt will appear here.</div>
</div>

</div>
</section>

<footer>
© 2026 AI Tools Hub. All Rights Reserved.
</footer>

<script>
const $ = id => document.getElementById(id);

function password(){
let chars=stringChars();
let result="";
for(let i=0;i<16;i++){
result+=chars[Math.floor(Math.random()*chars.length)];
}
$("passout").innerText=result;
}

function stringChars(){
return "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%";
}

function countWords(){
let text=$("wordtext").value;
let words=text.trim()?text.trim().split(/\\s+/).length:0;
$("wordout").innerText="Words: "+words+" | Characters: "+text.length;
}

function stylish(){
let name=$("nameinput").value.trim();
if(!name){$("nameout").innerText="Please enter a name.";return;}
let styles=["亗 "+name+" 亗","꧁༒"+name+"༒꧂","『"+name+"』","★彡"+name+"彡★","ツ "+name,"乂"+name+"乂"];
$("nameout").innerText=styles[Math.floor(Math.random()*styles.length)];
}

function bio(){
let name=$("bioinput").value.trim();
if(!name){$("bioout").innerText="Please enter your name or interest.";return;}
$("bioout").innerText="✨ "+name+" | Dream big 🚀 | Creating my own story.";
}

function colors(){
let result=[];
for(let i=0;i<5;i++){
let c="#"+Math.floor(Math.random()*16777215).toString(16).padStart(6,"0");
result.push(c);
}
$("colorout").innerHTML=result.map(c=>
'<span style="display:inline-block;background:'+c+
';padding:12px;border-radius:6px;margin:4px">'+c+'</span>'
).join("");
}

function promptBuilder(){
let value=$("promptinput").value.trim();
if(!value){$("promptout").innerText="Enter an idea first.";return;}
$("promptout").innerText="Create a high-quality result for: "+value+
". Make it creative, professional, detailed and visually appealing.";
}

$("search").addEventListener("input",function(){
let q=this.value.toLowerCase();
document.querySelectorAll(".tool").forEach(t=>{
t.style.display=t.innerText.toLowerCase().includes(q)?"block":"none";
});
});
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "app": "AI Tools Hub"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
