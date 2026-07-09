import os
import base64
import glob

# Path to the base64 directory
base_dir = "/tmp/file_attachments/base64"
files = glob.glob(os.path.join(base_dir, "*.txt"))

html_template = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mods Base64</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f0f2f5;
            color: #333;
            height: 100vh;
            display: flex;
            flex-direction: column;
            padding: 20px;
        }
        h1 {
            text-align: center;
            margin-bottom: 20px;
            font-size: 24px;
            color: #2c3e50;
        }
        .header-actions {
            text-align: center;
            margin-bottom: 20px;
        }
        .btn-copy-all {
            background-color: #27ae60;
            color: white;
            border: none;
            padding: 10px 20px;
            font-size: 16px;
            border-radius: 5px;
            cursor: pointer;
            transition: background-color 0.3s;
        }
        .btn-copy-all:hover {
            background-color: #2ecc71;
        }
        .grid-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            grid-template-rows: repeat(2, 1fr);
            gap: 20px;
            flex: 1;
            min-height: 0;
        }
        /* To make 5 items look good in 3x2 grid, we can center the last row if needed, or just let them fill. */
        .card {
            background: #fff;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            display: flex;
            flex-direction: column;
            padding: 15px;
            overflow: hidden;
        }
        .card h2 {
            font-size: 18px;
            margin-bottom: 10px;
            color: #2980b9;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .base64-content {
            flex: 1;
            background-color: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 4px;
            padding: 10px;
            font-family: monospace;
            font-size: 12px;
            resize: none;
            width: 100%;
            overflow-y: auto;
            word-wrap: break-word;
            margin-bottom: 10px;
        }
        .btn-copy {
            background-color: #3498db;
            color: white;
            border: none;
            padding: 10px;
            font-size: 14px;
            border-radius: 5px;
            cursor: pointer;
            transition: background-color 0.3s;
            width: 100%;
        }
        .btn-copy:hover {
            background-color: #2980b9;
        }
        .toast {
            visibility: hidden;
            min-width: 250px;
            background-color: #333;
            color: #fff;
            text-align: center;
            border-radius: 4px;
            padding: 16px;
            position: fixed;
            z-index: 1;
            left: 50%;
            bottom: 30px;
            font-size: 16px;
            transform: translateX(-50%);
        }
        .toast.show {
            visibility: visible;
            -webkit-animation: fadein 0.5s, fadeout 0.5s 2.5s;
            animation: fadein 0.5s, fadeout 0.5s 2.5s;
        }
        @-webkit-keyframes fadein {
            from {bottom: 0; opacity: 0;}
            to {bottom: 30px; opacity: 1;}
        }
        @keyframes fadein {
            from {bottom: 0; opacity: 0;}
            to {bottom: 30px; opacity: 1;}
        }
        @-webkit-keyframes fadeout {
            from {bottom: 30px; opacity: 1;}
            to {bottom: 0; opacity: 0;}
        }
        @keyframes fadeout {
            from {bottom: 30px; opacity: 1;}
            to {bottom: 0; opacity: 0;}
        }
    </style>
</head>
<body>

    <h1>Mods Base64 Converter</h1>

    <div class="header-actions">
        <button class="btn-copy-all" onclick="copyAll()">Copy Tất Cả (All Mods)</button>
    </div>

    <div class="grid-container">
        <!--CARDS_HERE-->
    </div>

    <div id="toast" class="toast">Đã copy!</div>

    <script>
        function showToast(message) {
            var toast = document.getElementById("toast");
            toast.innerText = message;
            toast.className = "toast show";
            setTimeout(function(){ toast.className = toast.className.replace("show", ""); }, 3000);
        }

        function copyText(id, modName) {
            var text = document.getElementById(id).value;
            navigator.clipboard.writeText(text).then(function() {
                showToast("Đã copy: " + modName);
            }, function(err) {
                console.error('Lỗi khi copy: ', err);
                showToast("Lỗi khi copy!");
            });
        }

        function copyAll() {
            var textareas = document.querySelectorAll('.base64-content');
            var allText = "";
            textareas.forEach(function(ta, index) {
                var modNum = index + 1;
                allText += "!bset tweakdefs" + modNum + " " + ta.value + "\\n";
            });
            navigator.clipboard.writeText(allText.trim()).then(function() {
                showToast("Đã copy toàn bộ tất cả các Mods!");
            }, function(err) {
                console.error('Lỗi khi copy: ', err);
                showToast("Lỗi khi copy!");
            });
        }
    </script>
</body>
</html>
"""

cards_html = ""

for i, filepath in enumerate(sorted(files)):
    filename = os.path.basename(filepath)
    mod_name = os.path.splitext(filename)[0]

    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Base64 encode
    encoded_bytes = base64.b64encode(content.encode('utf-8'))
    encoded_str = encoded_bytes.decode('utf-8')

    # Remove trailing '='
    encoded_str = encoded_str.rstrip('=')

    card = f"""
        <div class="card">
            <h2 title="{mod_name}">{mod_name}</h2>
            <textarea id="mod-{i}" class="base64-content" readonly>{encoded_str}</textarea>
            <button class="btn-copy" onclick="copyText('mod-{i}', '{mod_name}')">Copy Base64</button>
        </div>
    """
    cards_html += card

final_html = html_template.replace("<!--CARDS_HERE-->", cards_html)

with open("/app/index.html", "w", encoding='utf-8') as f:
    f.write(final_html)

print("Generated /app/index.html successfully.")
