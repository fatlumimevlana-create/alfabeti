<!DOCTYPE html>
<html lang="sq">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Kalkulatori i Mesatares - Dëftesa</title>
  <style>
    * {
      box-sizing: border-box;
      font-family: Arial, sans-serif;
    }
    body {
      margin: 0;
      background: #f4f6f9;
      color: #222;
      padding-bottom: 190px;
    }
    .header {
      background: #1976d2;
      color: #fff;
      padding: 14px 12px;
      text-align: center;
      position: sticky;
      top: 0;
      z-index: 10;
      box-shadow: 0 2px 5px rgba(0,0,0,0.15);
    }
    .header h1 {
      margin: 0;
      font-size: 18px;
    }
    .header p {
      margin: 4px 0 0;
      font-size: 12px;
      color: #e3f2fd;
    }
    .container {
      max-width: 520px;
      margin: 12px auto;
      padding: 0 10px;
    }
    .table-head {
      display: grid;
      grid-template-columns: 1fr 68px 68px;
      gap: 6px;
      font-weight: bold;
      font-size: 13px;
      color: #1976d2;
      padding: 6px 4px;
      align-items: center;
    }
    .table-head span:first-child {
      color: #333;
    }
    .table-head span:not(:first-child) {
      text-align: center;
    }
    .row {
      display: grid;
      grid-template-columns: 1fr 68px 68px;
      gap: 6px;
      align-items: center;
      background: #fff;
      padding: 6px 8px;
      border-radius: 6px;
      margin-bottom: 6px;
      border: 1px solid #e0e4e8;
    }
    .lenda-name {
      font-size: 14px;
      color: #222;
      word-break: break-word;
    }
    input[type="text"] {
      width: 100%;
      padding: 7px 4px;
      text-align: center;
      font-size: 14px;
      border: 1px solid #90a4ae;
      border-radius: 5px;
      outline: none;
    }
    input[type="text"]:focus {
      border-color: #1976d2;
      box-shadow: 0 0 0 2px rgba(25, 118, 210, 0.15);
    }
    .bottom-panel {
      position: fixed;
      left: 0;
      right: 0;
      bottom: 0;
      background: #fff;
      border-top: 2px solid #cfd8dc;
      padding: 10px 12px;
      box-shadow: 0 -2px 8px rgba(0,0,0,0.1);
    }
    .bottom-inner {
      max-width: 520px;
      margin: 0 auto;
    }
    .btn-group {
      display: flex;
      gap: 8px;
      margin-bottom: 8px;
    }
    button {
      border: none;
      border-radius: 6px;
      padding: 10px 12px;
      font-size: 14px;
      font-weight: bold;
      color: #fff;
      cursor: pointer;
    }
    .btn-calc {
      flex: 1;
      background: #2e7d32;
    }
    .btn-calc:active {
      background: #1b5e20;
    }
    .btn-clear {
      background: #546e7a;
      padding: 10px 14px;
    }
    .btn-clear:active {
      background: #37474f;
    }
    .result-box {
      font-size: 13px;
      font-weight: bold;
      line-height: 1.45;
      color: #333;
      white-space: pre-line;
    }
  </style>
</head>
<body>
  <div class="header">
    <h1>Kalkulatori i Notave &amp; Mesatares</h1>
    <p>Plotësoni notat nga 1 deri në 5 (p.sh. 4 ose 4,5)</p>
  </div>

  <div class="container">
    <div class="table-head">
      <span>Lënda</span>
      <span>Pjesa I</span>
      <span>Pjesa II</span>
    </div>
    <div id="lendet-list"></div>
  </div>

  <div class="bottom-panel">
    <div class="bottom-inner">
      <div class="btn-group">
        <button class="btn-calc" onclick="llogaritMesataren()">Llogarit Mesataren</button>
        <button class="btn-clear" onclick="pastroFushat()">Pastro</button>
      </div>
      <div id="rezultati" class="result-box">Mesatarja Pjesa I: -
Mesatarja Pjesa II: -
Mesatarja Përgjithshme: -</div>
    </div>
  </div>

  <script>
    const lendet = [
      "Gjuhë shqipe", "Gjuhë angleze", "Gjuhë gjermane", "Art muzikor",
      "Art figurativ", "Matematikë", "Fizikë", "Kimi", "Biologji",
      "Histori", "Gjeografi", "Ed. qytetare", "Ed. fizike", "TIK", "Mësim zgjedhor"
    ];

    const listContainer = document.getElementById("lendet-list");

    lendet.forEach((lenda, idx) => {
      const row = document.createElement("div");
      row.className = "row";
      row.innerHTML = `
        <div class="lenda-name">${lenda}</div>
        <input type="text" inputmode="decimal" id="p1_${idx}" placeholder="1-5" />
        <input type="text" inputmode="decimal" id="p2_${idx}" placeholder="1-5" />
      `;
      listContainer.appendChild(row);
    });

    function llogaritMesataren() {
      const notatP1 = [];
      const notatP2 = [];
      const rezEl = document.getElementById("rezultati");

      for (let i = 0; i < lendet.length; i++) {
        const raw1 = document.getElementById(`p1_${i}`).value.trim().replace(",", ".");
        if (!raw1) {
          alert(`Ju lutem plotësoni notën e Pjesës I për lëndën '${lendet[i]}'!`);
          return;
        }
        const n1 = Number(raw1);
        if (Number.isNaN(n1) || n1 < 1 || n1 > 5) {
          alert(`Nota te Pjesa I për '${lendet[i]}' duhet të jetë numër nga 1 deri në 5!`);
          return;
        }
        notatP1.push(n1);

        const raw2 = document.getElementById(`p2_${i}`).value.trim().replace(",", ".");
        if (raw2) {
          const n2 = Number(raw2);
          if (Number.isNaN(n2) || n2 < 1 || n2 > 5) {
            alert(`Nota te Pjesa II për '${lendet[i]}' duhet të jetë numër nga 1 deri në 5!`);
            return;
          }
          notatP2.push(n2);
        }
      }

      const mesP1 = notatP1.reduce((a, b) => a + b, 0) / lendet.length;
      let teksti = `Mesatarja Pjesa I: ${mesP1.toFixed(2)}\n`;

      if (notatP2.length === lendet.length) {
        const mesP2 = notatP2.reduce((a, b) => a + b, 0) / lendet.length;
        const mesVjetore = (mesP1 + mesP2) / 2;
        teksti += `Mesatarja Pjesa II: ${mesP2.toFixed(2)}\nMesatarja Përgjithshme: ${mesVjetore.toFixed(2)}`;
      } else if (notatP2.length > 0) {
        const mesP2Pjesshme = notatP2.reduce((a, b) => a + b, 0) / notatP2.length;
        teksti += `Mesatarja Pjesa II (pjesërisht - ${notatP2.length}/${lendet.length}): ${mesP2Pjesshme.toFixed(2)}\nMesatarja Përgjithshme: (Plotësoni të gjitha notat e Pjesës II)`;
      } else {
        teksti += `Mesatarja Pjesa II: (E pambushur)\nMesatarja Përgjithshme: (Plotësoni Pjesën II)`;
      }

      rezEl.textContent = teksti;
      rezEl.style.color = "#2e7d32";
    }

    function pastroFushat() {
      for (let i = 0; i < lendet.length; i++) {
        document.getElementById(`p1_${i}`).value = "";
        document.getElementById(`p2_${i}`).value = "";
      }
      const rezEl = document.getElementById("rezultati");
      rezEl.textContent = "Mesatarja Pjesa I: -\nMesatarja Pjesa II: -\nMesatarja Përgjithshme: -";
      rezEl.style.color = "#333333";
      document.getElementById("p1_0").focus();
    }
  </script>
</body>
</html>
