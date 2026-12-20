<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>שיבוץ עובדים לעמדות</title>
    <style>
        body { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; max-width: 920px; margin: 20px auto; padding: 0 15px; background: #f0f2f5; color: #1e293b; }
        .card { background: white; padding: 24px; border-radius: 12px; box-shadow: 0 4px 15px rgba(11, 34, 57, 0.08); margin-bottom: 20px; }
        .time-pair { display: inline-flex; align-items: center; gap: 5px; }
        h1, h2 { margin-top: 0; color: #0b2239; }
        .section-title { font-weight: bold; margin: 20px 0 8px; font-size: 16px; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; color: #0b2239; }
        .hint { font-size: 13px; color: #64748b; margin-bottom: 10px; }
        input[type="text"], input[type="time"], input[type="number"] { padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; font-family: inherit; }
        input[type="time"] { width: 115px; text-align: center; }
        .priority-input { width: 55px; text-align: center; font-weight: bold; color: #0b2239; }
        .shift-times { display: flex; gap: 25px; flex-wrap: wrap; }
        .time-group { display: flex; flex-direction: column; gap: 5px; font-weight: bold; font-size: 14px; color: #0b2239; }
        .dynamic-list { display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; }
        .dynamic-row { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; background: #f8fafc; padding: 8px 12px; border-radius: 8px; border: 1px solid #e2e8f0; }
        .name-input { flex: 1; min-width: 150px; max-width: 240px; }
        .btn-add { background: #0b2239; color: white; border: none; padding: 9px 16px; font-size: 14px; border-radius: 8px; cursor: pointer; font-weight: bold; transition: 0.2s; }
        .btn-add:hover { background: #163a5f; }
        .btn-remove { background: #fee2e2; color: #dc2626; border: none; width: 32px; height: 32px; border-radius: 8px; cursor: pointer; font-weight: bold; margin-right: auto; }
        .btn-submit { background: #0b2239; color: white; border: none; padding: 14px; font-size: 16px; border-radius: 8px; cursor: pointer; margin-top: 25px; width: 100%; font-weight: bold; transition: 0.2s; }
        .btn-submit:hover { background: #163a5f; }
        .btn-download { background: #15803d; color: white; border: none; padding: 12px 20px; font-size: 15px; border-radius: 8px; cursor: pointer; margin-top: 18px; width: 100%; font-weight: bold; transition: 0.2s; }
        .btn-download:hover { background: #166534; }
        .live-counts { display: flex; justify-content: center; gap: 25px; margin-top: 22px; padding: 12px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 16px; font-weight: bold; color: #0b2239; }
        .btn-submit { margin-top: 12px; }
        .btn-edit { background: #d97706; color: white; border: none; padding: 12px 20px; font-size: 15px; border-radius: 8px; cursor: pointer; margin-top: 10px; width: 100%; font-weight: bold; transition: 0.2s; }
        .btn-edit:hover { background: #b45309; }
        .btn-edit.active { background: #0284c7; }
        td.editable-cell { outline: 2px dashed #f59e0b; outline-offset: -3px; background: #fffbeb !important; cursor: text; }
        .drag-handle { cursor: grab; color: #64748b; font-size: 18px; padding: 4px 6px; user-select: none; touch-action: none; display: flex; align-items: center; }
        .drag-handle:active { cursor: grabbing; color: #0b2239; }
        .dynamic-row.dragging { opacity: 0.45; background: #e2e8f0; border: 1px dashed #0b2239; }



        #tableContainer { background: #ffffff; padding: 2px; }
        table { width: 100%; border-collapse: collapse; border: 2px solid #0b2239; background: #ffffff; }
        th { background: #0b2239; color: #ffffff; padding: 14px 10px; font-size: 18px; font-weight: 700; border: 1px solid #1e3a5f; text-align: center; }
        td { border: 1px solid #cbd5e1; padding: 12px 10px; text-align: center; font-size: 17px; font-weight: 700; color: #0f172a; background: #ffffff; }
        td.time-col { background: #0b2239; color: #ffffff; font-weight: 700; font-size: 16px; border-color: #1e3a5f; direction: ltr; width: 160px; }
        .th-content { display: inline-flex; align-items: center; justify-content: center; gap: 8px; }
        .th-icon { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
        .empty { color: #dc2626; background: #fef2f2; font-size: 15px; }
        .closed-cell { background: #ffffff; }
        .rest-cell { background: #dcfce7; color: #15803d; font-weight: 700; }
        .summary { margin-top: 18px; font-size: 15px; background: #f8fafc; padding: 14px; border-radius: 8px; border: 1px solid #cbd5e1; color: #0b2239; }
    </style>
</head>
<body>

<div class="card">
    <h1>שיבוץ עובדים לעמדות</h1>
    <div class="shift-times">
        <div class="time-group"><label>שעת התחלת משמרת:</label><input type="time" id="shiftStart" value="06:30"></div>
        <div class="time-group"><label>שעת סיום משמרת:</label><input type="time" id="shiftEnd" value="15:00"></div>
    </div>

    <div class="section-title">עמדות שמירה, סדר עדיפות ושעות פעילות</div>
    <div class="hint">טיפ: המספר מימין קובע את <b>סדר העדיפות לאיוש</b> (1 = הכי חשוב),  סדר העמודות בטבלה מאורגן לפי הסדר של השורות.</div>
    <div id="stationsList" class="dynamic-list"></div>
    <button type="button" class="btn-add" onclick="addStationRow()">+ הוסף עמדה</button>

    <div class="section-title">רשימת עובדים</div>
    <div id="workersList" class="dynamic-list"></div>
    <button type="button" class="btn-add" onclick="addWorkerRow()">+ הוסף עובד</button>

    <div id="liveCounts" class="live-counts">סה"כ עמדות: 0 &nbsp;|&nbsp; סה"כ עובדים: 0</div>

    <button type="button" class="btn-submit" onclick="generateSchedule()">צור שיבוץ</button>
</div>

<div class="card" id="resultCard" style="display:none;">
    <h2>טבלת שיבוץ</h2>
    <div id="tableContainer"></div>
    <div id="summaryContainer" class="summary"></div>
    <button type="button" class="btn-download" onclick="downloadTableImage()">הורד טבלה כתמונה</button>
    <button type="button" id="editTableBtn" class="btn-edit" onclick="toggleTableEdit()">ערוך שמות בטבלה</button>

</div>

<script>
    function updateLiveCounts() {
        const stCount = Array.from(document.querySelectorAll('.station-name')).filter(i => i.value.trim()).length;
        const wkCount = Array.from(document.querySelectorAll('.worker-name')).filter(i => i.value.trim()).length;
        const el = document.getElementById('liveCounts');
        if (el) el.innerHTML = `סה"כ עמדות: ${stCount} &nbsp;|&nbsp; סה"כ עובדים: ${wkCount}`;
    }

        function addStationRow(name = '', start = '', end = '', priority = null) {
        const list = document.getElementById('stationsList');
        const nextNum = priority !== null ? priority : list.children.length + 1;
        
        // שליפת שעות המשמרת המוזנות כרגע למעלה
        const currentShiftStart = document.getElementById('shiftStart').value;
        const currentShiftEnd = document.getElementById('shiftEnd').value;
        
        const s = start !== '' ? start : currentShiftStart;
        const e = end !== '' ? end : currentShiftEnd;
        
        const row = document.createElement('div');
        row.className = 'dynamic-row';
        row.draggable = true;
        row.innerHTML = `<span class="drag-handle" title="גרור לשינוי סדר">☰</span>
            <input type="number" min="1" class="priority-input station-priority" title="עדיפות (1 = ראשון)" value="${nextNum}">
            <input type="text" class="name-input station-name" placeholder="שם העמדה" value="${name}" oninput="updateLiveCounts()">
            <div class="time-pair"><span>מ:</span><input type="time" class="station-start" value="${s}"></div>
            <div class="time-pair"><span>עד:</span><input type="time" class="station-end" value="${e}"></div>
            <button type="button" class="btn-remove" onclick="this.parentElement.remove(); updateLiveCounts();">✕</button>`;

        // תמיכה בגרירה במחשב (Mouse Drag & Drop)
        row.addEventListener('dragstart', () => row.classList.add('dragging'));
        row.addEventListener('dragend', () => row.classList.remove('dragging'));

        // תמיכה בגרירה בנייד (Touch)
        const handle = row.querySelector('.drag-handle');
        handle.addEventListener('touchstart', () => row.classList.add('dragging'), { passive: true });
        handle.addEventListener('touchmove', (ev) => {
            ev.preventDefault();
            const touchY = ev.touches[0].clientY;
            const afterEl = getDragAfterElement(list, touchY);
            if (afterEl == null) list.appendChild(row);
            else list.insertBefore(row, afterEl);
        }, { passive: false });
        handle.addEventListener('touchend', () => row.classList.remove('dragging'));

        list.appendChild(row);
        updateLiveCounts();
    }

    function addWorkerRow(name = '', start = '', end = '') {
        // שליפת שעות המשמרת המוזנות כרגע למעלה
        const currentShiftStart = document.getElementById('shiftStart').value;
        const currentShiftEnd = document.getElementById('shiftEnd').value;
        
        const s = start !== '' ? start : currentShiftStart;
        const e = end !== '' ? end : currentShiftEnd;
        
        const row = document.createElement('div');
        row.className = 'dynamic-row';
        row.innerHTML = `<input type="text" class="name-input worker-name" placeholder="שם העובד" value="${name}" oninput="updateLiveCounts()">
            <div class="time-pair"><span>מ:</span><input type="time" class="worker-start" value="${s}"></div>
            <div class="time-pair"><span>עד:</span><input type="time" class="worker-end" value="${e}"></div>
            <button type="button" class="btn-remove" onclick="this.parentElement.remove(); updateLiveCounts();">✕</button>`;
        document.getElementById('workersList').appendChild(row);
        updateLiveCounts();
    }



    window.addEventListener('DOMContentLoaded', () => {
        addStationRow("לובי", "06:30", "15:00",1);
        ["מנוחה", "צוס א'","מנוחה", "חניון", "סייר א'", "מנוחה"].forEach((st, i) => addStationRow(st, "07:00", "15:00", i + 1));
        addStationRow("ספקים", "11:00", "12:00",2);
        addWorkerRow("מאבטח 1", "05:30", "15:00");
        addWorkerRow("מאבטח 2", "05:30", "15:00");
        addWorkerRow("מאבטח 3", "06:30", "15:00");
        addWorkerRow("מאבטח 4", "06:30", "15:00");
        addWorkerRow("מאבטח 5", "07:30", "19:30");
    });
    const toMins = t => { const [h, m] = (t || '00:00').split(':').map(Number); return h * 60 + m; };
    const toTime = m => `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
    const isRest = name => name.trim() === 'מנוחה';

    function getStationIcon(name) {
        const n = name.trim();
        if (n === 'שעות') return `<svg class="th-icon" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 14"/></svg>`;
        if (n.includes('חניון') || n.includes('רכב')) return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="th-icon"><path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/></svg>`;
        if (n.includes('צוס') ) return `<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="th-icon"><path d="M2 21a8 8 0 0 1 8-8 5 5 0 1 1 4.845-3.759"/><path d="M22 17.5c0 2.5-1.75 3.75-3.83 4.474a.5.5 0 0 1-.335-.005C15.75 21.25 14 20 14 17.5V14a.5.5 0 0 1 .5-.499c1 0 2.25-.6 3.12-1.36a.6.6 0 0 1 .76-.001c.875.765 2.12 1.36 3.12 1.36a.5.5 0 0 1 .5.5z"/></svg>`;
        if (n.includes('לובי') || n.includes('שער') || n.includes('קדמי')) return `<svg class="th-icon" viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>`;
        if (n.includes('סיור')) return `<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="th-icon"><path d="m17 21-1.774-4.119a2 2 0 0 0-.694-.85l-2.275-1.584a2 2 0 0 1-.74-2.317L13 8"/><path d="m6 21 2.429-1.62a2 2 0 0 0 .788-1.031l.442-1.325"/><path d="m7 12 1.16-2.32a2 2 0 0 1 1.046-.962l1.436-.575A2 2 0 0 1 11.385 8h2.174a2 2 0 0 1 1.897 1.367l.282.847a2 2 0 0 0 1.003 1.156L18 12"/><circle cx="14" cy="4" r="1" fill="currentColor"/></svg>`;
        if (n.includes('מנוחה')) return `<svg class="th-icon" viewBox="0 0 24 24"><path d="M18 8h1a4 4 0 0 1 0 8h-1"/><path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"/></svg>`;
        return '';
    }

            function findBestAssignment(openStations, availableWorkers, totalStationsCount) {
        let bestAssign = null, bestScore = Infinity;

        function backtrack(idx, used, current, score) {
            if (score >= bestScore) return;
            if (idx === openStations.length) {
                bestScore = score;
                bestAssign = [...current];
                return;
            }

            const stObj = openStations[idx];
            const st = stObj.name;
            const stDomIdx = stObj.domIndex;
            const rest = isRest(st);

            let cands = availableWorkers.filter(w => !used.has(w.name));

            const scoredCands = cands.map(w => {
                let p = 0;

                // מניעת הישארות באותה עמודה בדיוק (לפי מספר עמודה)
                if (w.lastDomIndex === stDomIdx) {
                    p += 25000;
                }

                // תנועה אלכסונית קבועה שמאלה (מעמודה X לעמודה X+1)
                if (w.lastDomIndex !== null) {
                    // כמה צעדים שמאלה העובד זז (במעגל)
                    const stepsLeft = (stDomIdx - w.lastDomIndex + totalStationsCount) % totalStationsCount;

                    if (stepsLeft === 1) {
                        // הצעד האידיאלי: תא אחד שמאלה!
                        p -= 5000;
                    } else if (stepsLeft === 2) {
                        // דילוג של תא אחד (למשל כשעמדה אחת בדרך סגורה)
                        p -= 2000;
                    } else if (stepsLeft === 0) {
                        p += 25000;
                    } else {
                        // ככל שמתרחקים מהתזוזה הטבעית שמאלה, הניקוד פחות מועדף
                        p += stepsLeft * 150;
                    }
                } else {
                    // עובד חדש שנכנס למשמרת באמצע היום - עדיפות להיכנס לפי הסדר הראשוני
                    p += w.initialOrder * 10;
                }

                // שמירה על איזון כמות עמדות עבודה ומנוחות לאורך כל היום
                if (rest) {
                    p += w.restCount * 80 - w.activeShifts * 120;
                } else {
                    p += w.activeShifts * 200 + w.stationCounts[st] * 60;
                }

                return { w, p };
            });

            scoredCands.sort((a, b) => a.p - b.p);

            for (let item of scoredCands) {
                used.add(item.w.name);
                current.push(item.w);
                backtrack(idx + 1, used, current, score + item.p);
                current.pop();
                used.delete(item.w.name);
            }

            // עדיפות איוש: עמדות עם מספר עדיפות נמוך מקבלות קנס כבד יותר אם יישארו ריקות
            const emptyPenalty = 1000000 - (stObj.priority * 40000);
            current.push(null);
            backtrack(idx + 1, used, current, score + emptyPenalty);
            current.pop();
        }

        backtrack(0, new Set(), [], 0);
        return bestAssign;
    }

    function generateSchedule() {
        isEditingTable = false;
        const editBtn = document.getElementById('editTableBtn');
        if (editBtn) {
            editBtn.innerText = 'ערוך שמות בטבלה';
            editBtn.classList.remove('active');
        }

        const shiftStart = toMins(document.getElementById('shiftStart').value);
        const shiftEnd = toMins(document.getElementById('shiftEnd').value);
        
        const stations = Array.from(document.querySelectorAll('#stationsList .dynamic-row')).map((r, i) => ({
            domIndex: i,
            priority: parseInt(r.querySelector('.station-priority').value) || (i + 1),
            name: r.querySelector('.station-name').value.trim(),
            start: toMins(r.querySelector('.station-start').value),
            end: toMins(r.querySelector('.station-end').value)
        })).filter(s => s.name);

        const workers = Array.from(document.querySelectorAll('#workersList .dynamic-row')).map((r, idx) => {
            const name = r.querySelector('.worker-name').value.trim();
            if (!name) return null;
            const counts = {}; stations.forEach(s => counts[s.name] = 0);
            return { 
                name, 
                initialOrder: idx,
                start: toMins(r.querySelector('.worker-start').value), 
                end: toMins(r.querySelector('.worker-end').value), 
                activeShifts: 0, 
                restCount: 0, 
                lastDomIndex: null,
                stationCounts: counts 
            };
        }).filter(Boolean);

        if (!stations.length || !workers.length || shiftStart >= shiftEnd) return alert("נא לוודא שכל הנתונים תקינים.");

        const sortedPts = [shiftStart];
        let firstRoundHour = shiftStart % 60 === 0 ? shiftStart + 60 : Math.ceil(shiftStart / 60) * 60;
        for (let t = firstRoundHour; t < shiftEnd; t += 60) sortedPts.push(t);
        sortedPts.push(shiftEnd);

        let html = '<table><thead><tr><th><div class="th-content">שעות ' + getStationIcon('שעות') + '</div></th>' + 
                   stations.map(s => `<th><div class="th-content">${s.name} ${getStationIcon(s.name)}</div></th>`).join('') + 
                   '</tr></thead><tbody>';

        for (let i = 0; i < sortedPts.length - 1; i++) {
            const sStart = sortedPts[i], sEnd = sortedPts[i + 1];
            html += `<tr><td class="time-col">${toTime(sStart)} – ${toTime(sEnd)}</td>`;
            
            // מריצים לפי סדר העמודות משמאל לימין כדי לשמור על תנועה רציפה
            const openStOrdered = stations.filter(s => s.start <= sStart && s.end >= sEnd);
            const availW = workers.filter(w => w.start <= sStart && w.end >= sEnd);
            const assign = findBestAssignment(openStOrdered, availW, stations.length);
            
            const assignMap = new Map();
            const assignedSet = new Set();
            openStOrdered.forEach((st, idx) => {
                const chosen = assign[idx];
                assignMap.set(st.domIndex, chosen);
                if (chosen) assignedSet.add(chosen.name);
            });

            workers.forEach(w => { 
                if (!assignedSet.has(w.name)) {
                    w.lastDomIndex = null;
                }
            });

            stations.forEach(st => {
                if (st.start > sStart || st.end < sEnd) {
                    html += '<td class="closed-cell"></td>';
                } else {
                    const ch = assignMap.get(st.domIndex);
                    if (ch) {
                        ch.lastDomIndex = st.domIndex;
                        ch.stationCounts[st.name]++;
                        if (isRest(st.name)) { ch.restCount++; html += `<td class="rest-cell">${ch.name}</td>`; }
                        else { ch.activeShifts++; html += `<td>${ch.name}</td>`; }
                    } else html += '<td class="empty">חוסר </td>';
                }
            });
            html += '</tr>';
        }
        document.getElementById('tableContainer').innerHTML = html + '</tbody></table>';
        document.getElementById('summaryContainer').innerHTML = '<strong>סיכום עמדות בפועל לכל עובד (לא כולל מנוחה):</strong><br>' +
            workers.map(w => `<b>${w.name}:</b> ${w.activeShifts} עמדות`).join(' &nbsp;|&nbsp; ');
        document.getElementById('resultCard').style.display = 'block';
    }


    function downloadTableImage() {
        const table = document.querySelector('#tableContainer table');
        if (!table) return;

        const rows = Array.from(table.querySelectorAll('tr'));
        const colCount = rows[0].children.length;
        const timeColWidth = 170;
        const dataColWidth = 140;
        const rowHeight = 52;
        const headerHeight = 60;

        const canvas = document.createElement('canvas');
        const scale = 2;
        const totalWidth = timeColWidth + (colCount - 1) * dataColWidth;
        const totalHeight = headerHeight + (rows.length - 1) * rowHeight;

        canvas.width = totalWidth * scale;
        canvas.height = totalHeight * scale;
        const ctx = canvas.getContext('2d');
        ctx.scale(scale, scale);

        ctx.fillStyle = '#ffffff';
        ctx.fillRect(0, 0, totalWidth, totalHeight);
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';

        rows.forEach((tr, rIdx) => {
            const cells = Array.from(tr.children);
            const y = rIdx === 0 ? 0 : headerHeight + (rIdx - 1) * rowHeight;
            const h = rIdx === 0 ? headerHeight : rowHeight;
            let currentX = totalWidth;

            cells.forEach((cell, cIdx) => {
                const w = cIdx === 0 ? timeColWidth : dataColWidth;
                currentX -= w;

                const isHeader = rIdx === 0;
                const isTimeCol = cIdx === 0;
                const isEmpty = cell.classList.contains('empty');
                const isRest = cell.classList.contains('rest-cell');

                if (isHeader || isTimeCol) ctx.fillStyle = '#0b2239';
                else if (isEmpty) ctx.fillStyle = '#fef2f2';
                else if (isRest) ctx.fillStyle = '#dcfce7';
                else ctx.fillStyle = '#ffffff';
                ctx.fillRect(currentX, y, w, h);

                ctx.strokeStyle = (isHeader || isTimeCol) ? '#1e3a5f' : '#cbd5e1';
                ctx.lineWidth = 1;
                ctx.strokeRect(currentX, y, w, h);

                if (isHeader || isTimeCol) {
                    ctx.fillStyle = '#ffffff';
                    ctx.font = isHeader ? 'bold 19px system-ui, sans-serif' : 'bold 16px system-ui, sans-serif';
                } else if (isEmpty) {
                    ctx.fillStyle = '#dc2626';
                    ctx.font = 'bold 15px system-ui, sans-serif';
               } else if (isRest) {
                    ctx.fillStyle = '#15803d';
                    ctx.font = 'bold 18px system-ui, sans-serif';

                } else {
                    ctx.fillStyle = '#0f172a';
                    ctx.font = 'bold 18px system-ui, sans-serif';
                }

                const text = cell.innerText.trim();
                ctx.fillText(text, currentX + w / 2, y + h / 2);
            });
        });

        ctx.strokeStyle = '#0b2239';
        ctx.lineWidth = 3;
        ctx.strokeRect(0, 0, totalWidth, totalHeight);

        const link = document.createElement('a');
        link.download = 'שיבוץ-עמדות.png';
        link.href = canvas.toDataURL('image/png');
        link.click();
    }
        let isEditingTable = false;

    function toggleTableEdit() {
        const table = document.querySelector('#tableContainer table');
        const btn = document.getElementById('editTableBtn');
        if (!table) return;

        isEditingTable = !isEditingTable;
        const cells = table.querySelectorAll('tbody td:not(.time-col):not(.closed-cell)');

        if (isEditingTable) {
            btn.innerText = 'סיים עריכה ועדכן סיכום';
            btn.classList.add('active');
            cells.forEach(td => {
                td.contentEditable = 'true';
                td.classList.add('editable-cell');
            });
            if (cells[0]) cells[0].focus();
        } else {
            btn.innerText = 'ערוך שמות בטבלה';
            btn.classList.remove('active');
            cells.forEach(td => {
                td.contentEditable = 'false';
                td.classList.remove('editable-cell');
                const txt = td.innerText.trim();
                if (txt === 'חוסר' || txt === '') {
                    td.innerText = 'חוסר';
                    td.classList.add('empty');
                } else {
                    td.classList.remove('empty');
                }
            });
            recalculateSummaryFromTable();
        }
    }

    function recalculateSummaryFromTable() {
        const table = document.querySelector('#tableContainer table');
        if (!table) return;

        const headers = Array.from(table.querySelectorAll('thead th')).map(th => th.innerText.trim());
        const counts = {};

        // אתחול ספירה לכל העובדים שהוזנו ברשימה למעלה
        document.querySelectorAll('.worker-name').forEach(input => {
            const name = input.value.trim();
            if (name) counts[name] = 0;
        });

        // ספירה מחדש מתוך תאי הטבלה (ללא עמודת שעות וללא עמודת מנוחה)
        table.querySelectorAll('tbody tr').forEach(tr => {
            Array.from(tr.children).forEach((td, colIdx) => {
                if (colIdx === 0) return;
                const stationName = headers[colIdx] || '';
                if (isRest(stationName)) return;

                const workerName = td.innerText.trim();
                if (workerName && workerName !== 'חוסר' && !td.classList.contains('closed-cell')) {
                    counts[workerName] = (counts[workerName] || 0) + 1;
                }
            });
        });

        const summaryItems = Object.entries(counts).map(([name, count]) => `<b>${name}:</b> ${count} עמדות`);
        document.getElementById('summaryContainer').innerHTML = 
            '<strong>סיכום עמדות בפועל לכל עובד (לא כולל מנוחה):</strong><br>' + summaryItems.join(' &nbsp;|&nbsp; ');
    }

</script>
</body>
</html>
