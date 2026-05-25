from datetime import datetime

THEATRE_CAPACITY = 100

movies = {
    "M001": ["Inception", "Christopher Nolan", "Sci-Fi", "7:00 PM", 75, "2010-07-16"],
    "M002": ["Interstellar", "Christopher Nolan", "Sci-Fi", "9:00 PM", 60, "2014-11-07"],
    "M003": ["The Dark Knight", "Christopher Nolan", "Action", "6:00 PM", 90, "2008-07-18"],
    "M004": ["Oppenheimer", "Christopher Nolan", "Biography", "8:00 PM", 50, "2023-07-21"],
    "M005": ["The Shawshank Redemption", "Frank Darabont", "Drama", "10:00 PM", 80, "1994-09-23"],
    "M006": ["The Godfather", "Francis Ford Coppola", "Crime", "11:00 PM", 70, "1972-03-24"],
    "M007": ["Pulp Fiction", "Quentin Tarantino", "Crime", "12:00 AM", 60, "1994-10-14"],
    "M008": ["The Matrix", "Lana Wachowski, Lilly Wachowski", "Sci-Fi", "1:00 AM", 50, "1999-03-31"],
    "M009": ["Forrest Gump", "Robert Zemeckis", "Drama", "2:00 AM", 40, "1994-07-06"],
    "M010": ["The Lord of the Rings: The Return of the King", "Peter Jackson", "Adventure", "3:00 AM", 30, "2003-12-17"],
    "M011": ["The Lion King", "Jon Favreau", "Animation", "4:00 AM", 20, "2019-07-19"],
    "M012": ["The Avengers", "Joss Whedon", "Action", "5:00 AM", 10, "2012-05-04"],
    "M013": ["The Social Network", "David Fincher", "Biography", "6:00 AM", 5, "2010-10-01"],
    "M014": ["The Silence of the Lambs", "Jonathan Demme", "Crime", "7:00 AM", 15, "1991-02-14"],
    "M015": ["The Departed", "Martin Scorsese", "Crime", "8:00 AM", 25, "2006-10-06"],
    "M016": ["The Prestige", "Christopher Nolan", "Drama", "9:00 AM", 35, "2006-10-20"],
    "M017": ["The Grand Budapest Hotel", "Wes Anderson", "Comedy", "10:00 AM", 45, "2014-09-19"],
    "M018": ["The Pianist", "Roman Polanski", "Drama", "11:00 AM", 55, "2002-09-24"],
    "M019": ["The Dark Knight Rises", "Christopher Nolan", "Action", "12:00 PM", 65, "2012-07-20"],
    "M020": ["The Lord of the Rings: The Fellowship of the Ring", "Peter Jackson", "Adventure", "1:00 PM", 75, "2001-12-19"],
    "M021": ["The Green Mile", "Frank Darabont", "Drama", "2:00 PM", 85, "1999-12-10"],
    "M022": ["The Sixth Sense", "M. Night Shyamalan", "Mystery", "3:00 PM", 95, "1999-08-06"],
    "M023": ["The Matrix Reloaded", "Lana Wachowski, Lilly Wachowski", "Sci-Fi", "4:00 PM", 90, "2003-05-15"],
    "M024": ["Scarface", "Brian De Palma", "Crime", "5:00 PM", 10, "1983-12-09"],
    "M025": ["Goodfellas", "Martin Scorsese", "Crime", "4:00 PM", 10, "1990-09-19"],
}


def get_sorted_movies(m, crit):
    if crit == "Alphabetical":
        return dict(sorted(m.items(), key=lambda x: x[1][0]))
    if crit == "Tickets Left":
        return dict(sorted(m.items(), key=lambda x: THEATRE_CAPACITY - x[1][4], reverse=True))
    if crit == "Popularity":
        return dict(sorted(m.items(), key=lambda x: x[1][4], reverse=True))
    if crit == "Latest Release":
        return dict(sorted(m.items(), key=lambda x: datetime.strptime(x[1][5], "%Y-%m-%d"), reverse=True))
    return m


def book_tickets(mid, n):
    avail = THEATRE_CAPACITY - movies[mid][4]
    if n <= avail:
        movies[mid][4] += n
        return True, THEATRE_CAPACITY - movies[mid][4]
    return False, avail


def generate_receipt(mid, n):
    mv = movies[mid]
    txt = (
        f"MOVIE TICKET RECEIPT\n---------------------\n"
        f"Movie: {mv[0]}\nShow Time: {mv[3]}\nTickets: {n}\n"
        f"Date: {datetime.now():%Y-%m-%d %H:%M:%S}\n---------------------\nThank you!\n"
    )
    open("receipt.txt", "w").write(txt)
    return "receipt.txt"
