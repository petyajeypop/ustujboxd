import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import Movie

def fill_movies():
    app = create_app()
    
    with app.app_context():
        print("заполняем бд")
        
        Movie.query.delete()
        
        movies = [
            Movie(
                title="The Godfather",
                description="An epic saga of the Corleone Sicilian mafia family.",
                genre="drama", year=1972, director="Francis Ford Coppola",
                poster="https://upload.wikimedia.org/wikipedia/en/1/1c/Godfather_ver1.jpg"
            ),
            Movie(
                title="The Shawshank Redemption",
                description="Two imprisoned men bond over years, finding solace and redemption.",
                genre="drama", year=1994, director="Frank Darabont",
                poster="https://upload.wikimedia.org/wikipedia/en/8/81/ShawshankRedemptionMoviePoster.jpg"
            ),
            Movie(
                title="Peter Pan's Neverland Nightmare",
                description="Wendy Darling strikes out in an attempt to rescue her brother Michael from 'the clutches of the evil Peter Pan.' Along the way she meets Tinkerbell, who will be seen taking heroin, believing that it's pixie dust.",
                genre="horror", year=2025, director="Scott Chambers",
                poster="https://upload.wikimedia.org/wikipedia/en/d/d7/Peter_Pan_Neverland_Nightmare_poster.jpg"
            ),
            Movie(
                title="Forrest Gump",
                description="The life story of a kind-hearted man from Alabama.",
                genre="drama", year=1994, director="Robert Zemeckis",
                poster="https://upload.wikimedia.org/wikipedia/en/6/67/Forrest_Gump_poster.jpg"
            ),
            Movie(
                title="Winnie-the-Pooh: Blood and Honey",
                description="After Christopher Robin abandons them for college, Pooh and Piglet embark on a bloody rampage as they search for a new source of food.",
                genre="horror", year=2023, director="Rhys Frake-Waterfield",
                poster="https://cdn.discordapp.com/attachments/1414180784553853041/1440445112864735403/image.png?ex=691e2e8d&is=691cdd0d&hm=a40b8ec2c364034b89c5c651cb6f21856a0d44890a3c4a593538e9aeb7a228d5&"
            ),
            Movie(
                title="Schindler's List",
                description="A German businessman saves Jewish lives during the Holocaust.",
                genre="drama", year=1993, director="Steven Spielberg",
                poster="https://upload.wikimedia.org/wikipedia/en/3/38/Schindler%27s_List_movie.jpg"
            ),
            Movie(
                title="Deathgasm",
                description="Two teenage boys unwittingly summon an ancient evil entity known as The Blind One by delving into black magic while trying to escape their mundane lives.",
                genre="horror", year=2015, director="Jason Lei Howden",
                poster="https://upload.wikimedia.org/wikipedia/en/5/50/Deathgasm-poster.jpg"
            ),
            Movie(
                title="Fight Club",
                description="An office worker forms an underground fight club.",
                genre="thriller", year=1999, director="David Fincher",
                poster="https://upload.wikimedia.org/wikipedia/en/f/fc/Fight_Club_poster.jpg"
            ),
            Movie(
                title="Bambi: The Reckoning",
                description="After a mother and son get in a car wreck, they soon become hunted by Bambi, a mutated grief-stricken deer on a deadly rampage seeking revenge for the death of his mother.",
                genre="horror", year=2025, director="Dan Allen",
                poster="https://upload.wikimedia.org/wikipedia/en/thumb/0/0b/Bambi_-_The_Reckoning_official_poster.jpg/250px-Bambi_-_The_Reckoning_official_poster.jpg"
            ),
            Movie(
                title="Interstellar",
                description="Researchers travel through a wormhole to save humanity.",
                genre="sci-fi", year=2014, director="Christopher Nolan",
                poster="https://upload.wikimedia.org/wikipedia/en/b/bc/Interstellar_film_poster.jpg"
            ),
            Movie(
                title="A Minecraft Movie",
                description="Four misfits are suddenly pulled through a mysterious portal into a bizarre cubic wonderland that thrives on imagination. To get back home they'll have to master this world while embarking on a quest with an unexpected expert crafter.",
                genre="comedy", year=2025, director="Jared Hess",
                poster="https://upload.wikimedia.org/wikipedia/en/6/66/A_Minecraft_Movie_poster.jpg"
            ),
            Movie(
                title="Jay and Silent Bob",
                description="The comic Bluntman and Chronic is based on real-life stoners Jay and Silent Bob, so when they get no profit from a big-screen adaptation, they set out to wreck the movie.",
                genre="comedy", year=2001, director="Kevin Smith",
                poster="https://upload.wikimedia.org/wikipedia/en/c/c5/Jay_and_Silent_Bob_Strike_Back_%28theatrical_poster%29.jpg"
            ),
            Movie(
                title="The Lighthouse",
                description="Two lighthouse keepers try to maintain their sanity while living on a remote and mysterious New England island in the 1890s.",
                genre="horror", year=2019, director="Robert Eggers",
                poster="https://cdn.discordapp.com/attachments/1414180784553853041/1440443916079071333/image.png?ex=691e2d6f&is=691cdbef&hm=99cd3ad650d2df50d0905f51e6c1662243f442c6ee1b66c2019c72acc5f553f4&"
            ),
            Movie(
                title="Winnie-the-Pooh: Blood and Honey 2",
                description="Not wanting to live in the shadows any longer, Winnie-the-Pooh, Piglet, Owl, and Tigger take their fight to the town of Ashdown, leaving a bloody trail of death and mayhem in their wake.",
                genre="horror", year=2024, director="Rhys Frake-Waterfield",
                poster="https://upload.wikimedia.org/wikipedia/en/c/ce/Winnie_the_Pooh_Blood_and_Honey_2_poster.jpg"
            ),
            Movie(
                title="остров пропавшего друга....",
                description="Двое друзей поехали на остров и один из них пропал....",
                genre="horror", year=2000, director="Ustuj Kaeru",
                poster="https://femboy.beauty/kcrrsR"
            )
        ]

        
        for movie in movies:
            db.session.add(movie)
        
        db.session.commit()
        print(f"добавлено {len(movies)} фильмов")

if __name__ == '__main__':
    fill_movies()