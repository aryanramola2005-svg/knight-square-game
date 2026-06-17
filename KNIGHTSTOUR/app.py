import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="♞ Knight's Tour PRO", layout="centered")

st.title("♞ Knight's Tour • PRO")

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
body {
    background:#0f0f1a;
    color:white;
    font-family:Arial;
    display:flex;
    flex-direction:column;
    align-items:center;
}

.controls {
    margin:10px;
}

button, select {
    margin:5px;
    padding:6px 10px;
    font-size:14px;
}

table {
    border-collapse: collapse;
}

td {
    width:70px;
    height:70px;
    text-align:center;
    vertical-align:middle;
    font-weight:bold;
    font-size:14px;
    transition: all 0.25s ease;
}

td:hover {
    transform: scale(1.08);
    cursor:pointer;
}

.knight {
    font-size:26px;
    transition: transform 0.25s ease;
}

.last {
    outline: 3px solid yellow;
}

</style>
</head>

<body>

<div class="controls">
<select id="size" onchange="resetGame()">
  <option value="5">5x5</option>
  <option value="6" selected>6x6</option>
  <option value="7">7x7</option>
  <option value="8">8x8</option>
</select>

<button onclick="resetGame()">🔄 Reset</button>
<button onclick="autoStep()">▶️ Step</button>
<button onclick="toggleAuto()">🤖 Auto</button>

Speed:
<input type="range" min="100" max="1000" value="400" id="speed">
</div>

<div id="hud"></div>
<table id="board"></table>

<script>
let N = 6;
const MOVE_X = [2,1,-1,-2,-2,-1,1,2];
const MOVE_Y = [1,2,2,1,-1,-2,-2,-1];

let board, knight, moveNum, auto=false, timer=null, lastMove=null;

function init(){
    board = Array.from({length:N}, () => Array(N).fill(-1));
    knight = [0,0];
    moveNum = 0;
    board[0][0] = 0;
    lastMove = [0,0];
}

function isSafe(x,y){
    return x>=0 && y>=0 && x<N && y<N && board[x][y]===-1;
}

function degree(x,y){
    let c=0;
    for(let k=0;k<8;k++){
        let nx=x+MOVE_X[k], ny=y+MOVE_Y[k];
        if(isSafe(nx,ny)) c++;
    }
    return c;
}

function getMoves(x,y){
    let m=[];
    for(let k=0;k<8;k++){
        let nx=x+MOVE_X[k], ny=y+MOVE_Y[k];
        if(isSafe(nx,ny)){
            m.push([nx,ny,degree(nx,ny)]);
        }
    }
    return m;
}

function render(){
    let moves = getMoves(knight[0], knight[1]);
    let minDeg = Math.min(...moves.map(m=>m[2]||999));

    let html="";
    for(let i=0;i<N;i++){
        html+="<tr>";
        for(let j=0;j<N;j++){
            let base=(i+j)%2==0?"#f0d9b5":"#b58863";
            let style=`background:${base}`;
            let content="";

            if(i===knight[0] && j===knight[1]){
                style="background:#1a2744;color:white";
                content = board[i][j] + "<br><span class='knight'>♞</span>";
            }
            else{
                let move = moves.find(m=>m[0]===i && m[1]===j);

                if(move){
                    let deg=move[2];
                    style = deg===minDeg
                        ? "background:#1a6b3a;color:white"
                        : "background:#8b1e2f;color:white";
                    content = deg;
                }
                else if(board[i][j] !== -1){
                    content = board[i][j];
                    style += ";opacity:0.5";
                }
            }

            if(lastMove && i===lastMove[0] && j===lastMove[1]){
                style += ";outline:3px solid yellow";
            }

            html += `<td onclick="move(${i},${j})" style="${style}">${content}</td>`;
        }
        html+="</tr>";
    }

    document.getElementById("board").innerHTML = html;

    document.getElementById("hud").innerHTML =
        `Move: ${moveNum} | Remaining: ${N*N - moveNum - 1}`;
}

function move(r,c){
    let [kx,ky]=knight;
    let dx=Math.abs(r-kx), dy=Math.abs(c-ky);

    if(!(dx===1&&dy===2||dx===2&&dy===1)) return;
    if(board[r][c]!==-1) return;

    moveNum++;
    board[r][c]=moveNum;
    knight=[r,c];
    lastMove=[r,c];

    render();
}

function autoStep(){
    let moves = getMoves(knight[0], knight[1]);
    if(moves.length===0) return;

    let best = moves.reduce((a,b)=> a[2]<b[2]?a:b);
    move(best[0], best[1]);
}

function toggleAuto(){
    auto = !auto;
    if(auto){
        runAuto();
    } else {
        clearTimeout(timer);
    }
}

function runAuto(){
    if(!auto) return;

    autoStep();

    let moves = getMoves(knight[0], knight[1]);
    if(moves.length===0){
        auto=false;
        return;
    }

    let speed = document.getElementById("speed").value;
    timer = setTimeout(runAuto, speed);
}

function resetGame(){
    N = parseInt(document.getElementById("size").value);
    init();
    render();
}

init();
render();
</script>

</body>
</html>
""", height=750)