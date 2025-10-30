from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# HTML Templates
HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>VakeelSaab - Legal Services</title>
    <style>
        body {
            font-family: 'Georgia', serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            color: #764ba2;
            text-align: center;
            margin-bottom: 10px;
            font-size: 2.5em;
        }
        .tagline {
            text-align: center;
            color: #d32f2f;
            font-style: italic;
            margin-bottom: 30px;
            font-size: 1.3em;
            font-weight: bold;
        }
        .story {
            background: #fff9e6;
            padding: 25px;
            border-radius: 5px;
            margin: 20px 0;
            border-left: 5px solid #ffc107;
            line-height: 1.9;
            font-size: 1.05em;
        }
        .dialogue-box {
            background: linear-gradient(135deg, #f3e5f5 0%, #e1bee7 100%);
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            border-left: 5px solid #764ba2;
            font-size: 1.05em;
            font-style: italic;
        }
        .cta-button {
            display: block;
            width: 350px;
            margin: 30px auto;
            padding: 18px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-align: center;
            text-decoration: none;
            border-radius: 5px;
            font-size: 1.3em;
            font-weight: bold;
            transition: all 0.3s;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.6);
        }
        .footer {
            text-align: center;
            margin-top: 40px;
            color: #666;
            font-size: 14px;
            padding-top: 20px;
            border-top: 2px solid #eee;
        }
        .highlight {
            color: #d32f2f;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚖️ VakeelSaab's Office</h1>
        
        
        <div class="story">

            
            <p>
                When power silences truth, one voice rises to question it — fearless, unyielding, and righteous. Vakeel Saab is not just a lawyer; he is a revolution draped in formals, a defender of dignity, and the echo of every unheard cry. He stands where society looks away, fights when others falter, and believes that justice isn’t a privilege — it’s a right. His courtroom isn’t bound by four walls; it extends into every system, every code, and every heart that dares to stand for what’s right. Because in the end, one verdict reigns supreme — “Satyameva Jayathe.”
            </p>
            
            

        <a href="/header" class="cta-button">
            🚪 Start Your Investigation →
        </a>

        
        </div>
    </div>
</body>
</html>
"""

HEADER_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>VakeelSaab - Header Check</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            color: #764ba2;
            text-align: center;
        }
        .error {
            background: #ffe6e6;
            color: #cc0000;
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
            border-left: 5px solid #cc0000;
        }
    </style>
</head>
<body>
    <!-- {{ hint }} -->
    <div class="container">
        <h1>⚠️ Access Restricted</h1>
        <div class="error">
            <p><strong>{{ message }}</strong></p>
        </div>
    </div>
</body>
</html>
"""

CALCULATOR_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>VakeelSaab - Legal Calculator</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 600px;
            margin: 50px auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 15px 50px rgba(0,0,0,0.3);
        }
        h1 {
            color: #764ba2;
            text-align: center;
            margin-bottom: 10px;
        }
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-style: italic;
        }
        .calculator {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 10px;
        }
        .display {
            background: white;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            border: 2px solid #667eea;
        }
        input[type="text"] {
            width: 100%;
            padding: 15px;
            font-size: 24px;
            border: none;
            text-align: right;
            font-family: 'Courier New', monospace;
            box-sizing: border-box;
        }
        .keys {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
        }
        button {
            padding: 20px;
            font-size: 18px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            transition: all 0.3s;
            font-weight: bold;
        }
        .number, .operator {
            background: #e9ecef;
            color: #333;
        }
        .number:hover, .operator:hover {
            background: #dee2e6;
            transform: scale(1.05);
        }
        .equals {
            background: #667eea;
            color: white;
            grid-column: span 2;
        }
        .equals:hover {
            background: #5568d3;
        }
        .clear {
            background: #dc3545;
            color: white;
            grid-column: span 2;
        }
        .clear:hover {
            background: #c82333;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1><i class="fas fa-balance-scale"></i> VakeelSaab's Legal Calculator</h1>
        <p class="subtitle">Calculate your legal fees and case charges</p>
        
        <div class="calculator">
            <div class="display">
                <form method="GET" action="/calculate">
                    <input type="text" name="expression" id="display" readonly value="" size="16">
                </form>
            </div>
            <div class="keys">
                <button class="number" onclick="addToDisplay('7')">7</button>
                <button class="number" onclick="addToDisplay('8')">8</button>
                <button class="number" onclick="addToDisplay('9')">9</button>
                <button class="operator" onclick="addToDisplay('/')">/</button>
                
                <button class="number" onclick="addToDisplay('4')">4</button>
                <button class="number" onclick="addToDisplay('5')">5</button>
                <button class="number" onclick="addToDisplay('6')">6</button>
                <button class="operator" onclick="addToDisplay('*')">*</button>
                
                <button class="number" onclick="addToDisplay('1')">1</button>
                <button class="number" onclick="addToDisplay('2')">2</button>
                <button class="number" onclick="addToDisplay('3')">3</button>
                <button class="operator" onclick="addToDisplay('-')">-</button>
                
                <button class="number" onclick="addToDisplay('0')">0</button>
                <button class="number" onclick="addToDisplay('.')">.</button>
                <button class="operator" onclick="addToDisplay('+')">+</button>
                <button class="equals" onclick="calculate()">=</button>
                
                <button class="clear" onclick="clearDisplay()">Clear</button>
                <button class="operator" onclick="addToDisplay('(')">(</button>
                <button class="operator" onclick="addToDisplay(')')">)</button>
            </div>
        </div>
    </div>

    <script>
        function addToDisplay(value) {
            document.getElementById('display').value += value;
        }
        
        function clearDisplay() {
            document.getElementById('display').value = '';
        }
        
        function calculate() {
            const expression = document.getElementById('display').value;
            window.location.href = '/calculate?expression=' + encodeURIComponent(expression);
        }
        
        document.getElementById('display').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                calculate();
            }
        });
    </script>
</body>
</html>
"""

RESULT_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>VakeelSaab - Calculation Result</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 600px;
            margin: 50px auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            color: #764ba2;
            text-align: center;
        }
        .result {
            background: #e8f5e9;
            padding: 30px;
            border-radius: 5px;
            text-align: center;
            font-size: 24px;
            margin: 20px 0;
            border-left: 5px solid #4caf50;
        }
        .back {
            text-align: center;
            margin-top: 20px;
        }
        .back a {
            color: #667eea;
            text-decoration: none;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Calculation Result</h1>
        <div class="result">
            <strong>Result:</strong> {{ result }}
        </div>
        <div class="back">
            <a href="/calculator">← Back to Calculator</a>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return HOME_PAGE

@app.route('/header')
def header_check():
    user_agent = request.headers.get('User-Agent', '')
    referer = request.headers.get('Referer', '')
    
    # Step 1: Check User-Agent
    if 'V4k33lS44bAg3nt' not in user_agent:
        message = f"Sorry, it seems as if your user agent is not correct, in order to access this website. The one you supplied is: {user_agent}"
        hint = "V4k33lS44bAg3nt"
        return render_template_string(HEADER_PAGE, message=message, hint=hint)
    
    # Step 2: Check Referer
    if 'courtoflaw.com' not in referer:
        message = 'Sorry, it seems as if you did not just come from the site, "courtoflaw.com".'
        hint = "courtoflaw.com"
        return render_template_string(HEADER_PAGE, message=message, hint=hint)
    
    # Step 3: Both headers correct - redirect to calculator
    return redirect(url_for('calculator'))

@app.route('/calculator')
def calculator():
    return CALCULATOR_PAGE

@app.route('/calculate')
def calculate():
    expression = request.args.get('expression', '')
    
    if not expression:
        return redirect(url_for('calculator'))
    
    try:
        # Vulnerable eval - this is intentional for CTF
        result = eval(expression)
        return render_template_string(RESULT_PAGE, result=result)
    except Exception as e:
        return render_template_string(RESULT_PAGE, result=f"Error: {str(e)}")

@app.route('/s3cr3t_c4s3_f1l3s')
def secret_files():
    flag_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>VakeelSaab - Secret Case Files</title>
        <style>
            body {
                font-family: 'Courier New', monospace;
                background: #0a0a0a;
                color: #00ff00;
                margin: 0;
                padding: 20px;
                min-height: 100vh;
            }
            .container {
                max-width: 800px;
                margin: 50px auto;
                background: #1a1a1a;
                padding: 40px;
                border-radius: 10px;
                border: 2px solid #00ff00;
                box-shadow: 0 0 30px rgba(0,255,0,0.3);
            }
            h1 {
                color: #00ff00;
                text-align: center;
                text-shadow: 0 0 10px #00ff00;
            }
            .flag {
                background: #000;
                padding: 30px;
                border-radius: 5px;
                text-align: center;
                font-size: 24px;
                margin: 30px 0;
                border: 2px solid #00ff00;
                color: #00ff00;
                letter-spacing: 2px;
            }
            .ascii-art {
                text-align: center;
                color: #00ff00;
                line-height: 1.2;
                margin: 20px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="ascii-art">
    <pre>
    ██╗   ██╗ █████╗ ██╗  ██╗███████╗███████╗██╗     ███████╗ █████╗  █████╗ ██████╗ 
    ██║   ██║██╔══██╗██║ ██╔╝██╔════╝██╔════╝██║     ██╔════╝██╔══██╗██╔══██╗██╔══██╗
    ██║   ██║███████║█████╔╝ █████╗  █████╗  ██║     ███████╗███████║███████║██████╔╝
    ╚██╗ ██╔╝██╔══██║██╔═██╗ ██╔══╝  ██╔══╝  ██║     ╚════██║██╔══██║██╔══██║██╔══██╗
     ╚████╔╝ ██║  ██║██║  ██╗███████╗███████╗███████╗███████║██║  ██║██║  ██║██████╔╝
      ╚═══╝  ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ 
    </pre>
            </div>
            <h1>🏆 CONFIDENTIAL CASE FILES 🏆</h1>
            <div class="flag">
                <p><strong>CONGRATULATIONS!</strong></p>
                <p>You've successfully accessed VakeelSaab's secret case files!</p>
                <p style="margin-top: 30px; font-size: 28px;">
                    <strong>ctf{m4tch_Out_f0r_th3_m0ng00s3}</strong>
                </p>
            </div>
            <p style="text-align: center; margin-top: 30px;">
                <em>"In the court of law, knowledge is the greatest weapon."</em><br>
                - VakeelSaab
            </p>
        </div>
    </body>
    </html>
    """
    return flag_html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)