import streamlit as st
import sqlite3

conn = sqlite3.connect("train_data.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS trains(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    source TEXT,
    destination TEXT,
    seats INTEGER
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    train_id INTEGER,
    passenger TEXT,
    seats_booked INTEGER
)""")

conn.commit()
def add(name,source,destn,seats):
  cur.execute('INSERT INTO trains(name,source,destn,seats) VALUES (?,?,?,?)',(name,source,destn,seats))
  conn.commit()
 def view_trains():
  cur.execute('SELECT *  FROM train')
  return cur.fetchall()
def getbook():
  cur.execute('SELECT * FROM bookings')
  return cur.fetchall()
def book(train_id, pname, seat_count):
    cur.execute('SELECT seats FROM trains WHERE id=?', (train_id,))
    data = cur.fetchone()
    if data and data[0] >= seat_count:
        cur.execute('UPDATE trains SET seats=seats-? WHERE id=?', (seat_count, train_id))
        cur.execute('INSERT INTO bookings(train_id, pname, seats) VALUES (?,?,?)', (train_id, pname, seat_count))
        conn.commit()
        return True
    return False
 def getbook():
    cur.execute('SELECT * FROM bookings')
    return cur.fetchall()

st.title ("Railway Reservation System")
menu=st.sidebar.radio("Menu",['Add train','View Trains','Book Ticket','View Bookings'])
if menu=="Add Train":
  st.subheader("Add Train")
  n=st.text_input("Enter the name of the train")
  src=st.text_input("Enter the name of the source station")
  dst=st.text_input("Enter the name of the destination station")
  seat=st.text_input("Enter the number of seats")
  if st.button("Add Train"):
    add(n,src,dst,seat)
    st.success("Added successfully")
  else:
    st.warning("Fill all the fields")

elif menu=="View Train":
  st.subheader("View Trains")
  result=view_trains()
    if result:
        for t in result:
            st.write(f"ID: {t[0]} | {t[1]} ({t[2]} ➜ {t[3]}) | Seats: {t[4]}")
    else:
        st.info("No trains are available")

elif menu =="Book Train":
  st.subheader("Book Train")
  result=view_trains()
  if result:
    options = [f"{t[0]} - {t[1]} ({t[2]}→{t[3]})" for t in result]
    ch = st.selectbox("Select Train", options)
    train_id=int(ch.split(" - ")[0])
    pname=st.text_input("Passenger Name")
    seatreq=st.number_input("Seats to book ", min_value=1)
    if st.button("Book Now"):
      if pname:
        if book(train_id,pname,seatreq):
          st.success("Booking Successful")
        else:
          st.error("Not enough seats")
      else:
        st.warning("Enter passenger name")
  else:
    st.info("No trains are available")

elif menu== "View Bookings":
  st.subheader("View Bookings")
  d=getbook()
  if d:
    for b in d:
       st.write(f"Booking ID: {b[0]} | Train ID: {b[1]} | Name: {b[2]} | Seats: {b[3]}")
    else:
        st.info("No bookings yet.")
st.markdown("---")
with open("railway_app.py", "w") as f:
    f.write(code)

