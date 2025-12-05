from flask import Flask, request

app = Flask(__name__)

def hitung (a,b):
    total=a+b
    return total

def kurang (a,b):
    total=a-b
    return total

def kali (a,b):
    total=a*b
    return total

def bagi (a,b):
    total=a/b
    return total  

def pangkat (a,b):
    total=a**b
    return total  



@app.route('/', methods=['GET', 'POST'])
def kalkulator():
    hasil = ""

    if request.method == "POST":
        try:
            a = int(request.form['a'])
            b = int(request.form['b'])
            op = request.form['op']

            if op == '+':
                hasil = hitung(a, b)
            elif op == '-':
                hasil = kurang(a, b)
            elif op == '*':
                hasil = kali(a, b)
            elif op == '/':
                hasil = bagi(a, b)
            elif op == '**':
                hasil = pangkat(a, b)
            else:
                hasil = "Operator tidak valid!"
                
        except:
            hasil = "eror"

    return f"""
    <div style="display:flex; justify-content:center; align-items:center; height:100vh;">
    <div style="text-align:center; border:1px solid #ccc; padding:20px; border-radius:10px; width:300px;">

    <h2>KALKULATOR</h2>

    <form method="POST">
        Angka pertama:<br>
        <input type="number" name="a" step="int" required
               oninput="this.value=this.value.replace(/[^0-9.-]/g,'')" 
               pattern="[0-9]*"><br><br>

        Angka kedua:<br>
        <input type="number" name="b" step="int" required
               oninput="this.value=this.value.replace(/[^0-9.-]/g,'')" 
               pattern="[0-9]*"><br><br>

        Operator:<br>
        <select name="op">
            <option value="+">tambah</option>
            <option value="-">kurang</option>
            <option value="*">kali</option>
            <option value="/">bagi</option>
            <option value="**">pangkat</option>
        </select><br><br>

        <button type="submit">Hitung</button>
    </form>

    <h3>Hasil: {hasil}</h3>
    """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)