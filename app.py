from flask import *
app=Flask(__name__)
app.secret_key="shiv@9488"

import sqlite3 as sq

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/lost")
def lost():
    return render_template("lost.html")

@app.route("/found")
def found():
    return render_template("found.html")

@app.route("/about")
def about():
    return render_template("About.html")

@app.route("/login")
def login():
    session.pop('username',None)
    return render_template("Admin_login.html")

@app.route("/dashboard")
def dashboard():
     con=sq.connect("findmydoc.db")
     cur=con.cursor()
     cur.execute("select count(*) from lostdata")
     lost=cur.fetchone()[0]
     cur.execute("select count(*) from founddata")
     found=cur.fetchone()[0]
     
     cur.execute("""
        SELECT COUNT(*)
        FROM lostdata
        INNER JOIN founddata
        ON lostdata.document_type = founddata.document_type
        AND lostdata.document_no = founddata.document_no
        AND lostdata.city = founddata.city
        """)

     match = cur.fetchone()[0]
     con.commit()
     return render_template("dashboard.html",lost=lost,found=found,match=match)



@app.route("/found_formsave",methods=["GET","POST"])
def found_formsave():
    if request.method=="POST":
        fn=request.form["name"]
        ph=request.form["phone"]
        dt=request.form["document-type"]
        dn=request.form["document-no"]
        ct=request.form["city"]

        con=sq.connect("findmydoc.db")
        cur=con.cursor()
        cur.execute("create table if not exists founddata(id INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(50),phone varchar (10),document_type varchar(50),document_no varchar(20),city varchar(20))")
        cur.execute("insert into founddata (name,phone,document_type,document_no,city)  values(?,?,?,?,?)",[fn,ph,dt,dn,ct])
        con.commit()
        con.close()
        return render_template("found_reg.html")
    else:
        return ("failed found register")

@app.route("/lost_formsave",methods=["GET","POST"])
def lost_formsave():
    if request.method=="POST":
        fn=request.form["name"]
        ph=request.form["phone"]
        dt=request.form["document-type"]
        dn=request.form["document-no"]
        ct=request.form["city"]

        con=sq.connect("findmydoc.db")
        cur=con.cursor()
        cur.execute("create table if not exists lostdata(id INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(50),phone varchar (10),document_type varchar(50),document_no varchar(20),city varchar(20))")
        cur.execute("insert into lostdata (name,phone,document_type,document_no,city)  values(?,?,?,?,?)",[fn,ph,dt,dn,ct])
        con.commit()
        con.close()
        return render_template("lost_reg.html")
    else:
        return ("failed lost register") 

@app.route("/admin_formsave",methods=["GET","POST"])
def admin_formsave():
    if request.method=="POST":
        em=request.form["email"]
        ps=request.form["password"]

        con=sq.connect("findmydoc.db")
        cur=con.cursor()
        # cur.execute("create table if not exists Adminlogin(id INTEGER PRIMARY KEY AUTOINCREMENT, email varchar(50),password varchar(10))")
        # cur.execute("insert into Adminlogin (email,password)  values(?,?)",[em,ps])
        cur.execute("select * from Adminlogin where email=? and password=?",[em,ps])
        data=cur.fetchone()
        print(data)
        con.commit()
        if data:
            session['username']=data[1]
            return "<script> window.alert('welcome Admin'); window.location.href='/dashboard' </script>"
        else:
            return "<script> window.alert('Login failed'); window.location.href='/login' </script>"
    else:
        return ("failed Admin register")        

@app.route("/found_viewdata")
def found_viewdata():
     con=sq.connect("findmydoc.db")
     cur=con.cursor()
     cur.execute("select * from founddata")
     data=cur.fetchall()
     con.commit()
     return render_template("found_viewdata.html", data=data)


@app.route("/lost_viewdata")
def lost_viewdata():
     con=sq.connect("findmydoc.db")
     cur=con.cursor()
     cur.execute("select * from lostdata")
     data=cur.fetchall()
     con.commit()
     return render_template("lost_viewdata.html", data=data)

@app.route("/matched_viewdata")
def matched_viewdata():
    con=sq.connect("findmydoc.db")
    cur=con.cursor()
    cur.execute("""
        SELECT
            lostdata.name,
            lostdata.phone,
            lostdata.document_type,
            lostdata.document_no,
            lostdata.city,
            founddata.name,
            founddata.phone
        FROM lostdata
        INNER JOIN founddata
        ON lostdata.document_type = founddata.document_type
        AND lostdata.document_no = founddata.document_no
        AND LOWER(TRIM(lostdata.city)) = LOWER(TRIM(founddata.city))
    """)
    matched=cur.fetchall()
    return render_template("matched_viewdata.html",matched=matched)

@app.route("/delete/<string:id>",methods=["GET","POST"])
def delete(id):
    con=sq.connect("findmydoc.db")
    cur=con.cursor()
    cur.execute("delete from founddata where document_no=?",[id])
    data1=cur.fetchall()
    print(data1)
    # cur.execute("SELECT * FROM founddata")
    # found = cur.fetchall()
    # print("Found Data:", found)

    cur.execute("delete from lostdata where document_no=?",[id])
    data2=cur.fetchall()
    print(data2)
    # cur.execute("SELECT * FROM lostdata")
    # lost = cur.fetchall()
    # print("Lost Data:", lost)
    con.commit()
    con.close()
    return redirect(url_for("matched_viewdata"))

@app.route("/delete_found/<int:id>")
def delete_found(id):
     con=sq.connect("findmydoc.db")
     cur=con.cursor()
     cur.execute("delete from founddata where id=?",[id])
     con.commit()
     con.close()
     return redirect(url_for("found_viewdata"))

@app.route("/delete_lost/<int:id>")
def delete_lost(id):
     con=sq.connect("findmydoc.db")
     cur=con.cursor()
     cur.execute("delete from lostdata where id=?",[id])
     con.commit()
     con.close()
     return redirect(url_for("lost_viewdata"))



if __name__=="__main__":
    app.run(debug=True)