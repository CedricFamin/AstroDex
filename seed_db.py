import requests
from bs4 import BeautifulSoup
from app import app, db
from app import AstroObject

# URL of the Wikipedia page containing the Messier catalog
url = "https://en.wikipedia.org/wiki/List_of_Messier_objects"

# Send a GET request to fetch the raw HTML content
# Read the HTML file
with open("wikipedia.html", "r", encoding="utf-8") as f:
    html_content = f.read()
soup = BeautifulSoup(html_content, 'html.parser')

# Find the table containing the Messier objects
table = soup.find('table', {'class': 'wikitable'})

with app.app_context():
    for row in table.find_all("tr")[1:]:
        cols = row.find_all(["td", "th"])
        if len(cols) >= 11:  # Ensure all expected columns are present
            try:
                messier_number = int(cols[0].text.strip().replace("M", "").split("[")[0])
                ngc_ic = cols[1].text.strip()
                name = cols[2].text.strip() if cols[2].text.strip() != '—' else cols[0].text.strip()
                # Image is ignored for now
                obj_type = cols[4].text.strip()
                distance = cols[5].text.strip()
                constellation = cols[6].text.strip()
                magnitude = cols[7].text.strip()
                apparent_size = cols[8].text.strip()
                right_ascension = cols[9].text.strip()
                declination = cols[10].text.strip()

                astro_obj = AstroObject(
                    messier_number=messier_number,
                    ngc_ic=ngc_ic,
                    name=name,
                    type=obj_type,
                    distance=distance,
                    constellation=constellation,
                    magnitude=magnitude,
                    apparent_size=apparent_size,
                    right_ascension=right_ascension,
                    declination=declination,
                    image_filename=None,
                    date_discovered=None,
                    description=None,
                    notes=None
                )

                db.session.add(astro_obj)
                db.session.commit()
                print(f"Added {name} (M{messier_number})")

            except Exception as e:
                print(f"Error processing row: {e}")
                continue

    print("Database seeding complete!")