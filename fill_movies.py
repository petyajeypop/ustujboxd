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
                description_short="The aging patriarch of an organized crime dynasty transfers control to his reluctant son.",
                description_full="The Godfather is a 1972 American crime film directed by Francis Ford Coppola. The story, spanning 1945 to 1955, focuses on the powerful Italian-American crime family of Don Vito Corleone. When the don's youngest son, Michael, reluctantly joins the Mafia, he becomes involved in the inevitable cycle of violence and betrayal. The film stars Marlon Brando and Al Pacino and is considered one of the greatest films in world cinema.",
                genre="Drama",
                year=1972,
                director="Francis Ford Coppola",
                actors="Marlon Brando, Al Pacino, James Caan, Robert Duvall, Diane Keaton",
                poster="https://upload.wikimedia.org/wikipedia/en/1/1c/Godfather_ver1.jpg"
            ),
            Movie(
                title="The Shawshank Redemption",
                description_short="Two imprisoned men bond over years, finding solace and redemption.",
                description_full="The Shawshank Redemption is a 1994 American prison drama film written and directed by Frank Darabont, based on the 1982 Stephen King novella Rita Hayworth and Shawshank Redemption. It tells the story of banker Andy Dufresne, who is sentenced to life in Shawshank State Penitentiary for the murders of his wife and her lover, despite his claims of innocence. Over the following two decades, he befriends a fellow prisoner, Ellis 'Red' Redding, and becomes instrumental in a money-laundering operation led by the prison warden.",
                genre="drama",
                year=1994,
                director="Frank Darabont",
                actors="Tim Robbins, Morgan Freeman, Bob Gunton, William Sadler",
                poster="https://upload.wikimedia.org/wikipedia/en/8/81/ShawshankRedemptionMoviePoster.jpg"
            ),
            Movie(
                title="Peter Pan's Neverland Nightmare",
                description_short="Wendy Darling strikes out to rescue her brother Michael from the evil Peter Pan.",
                description_full="Peter Pan's Neverland Nightmare is a 2025 horror film that reimagines the classic J.M. Barrie story through a dark and twisted lens. When Wendy Darling's brother Michael goes missing, she discovers he's been taken to Neverland by a malevolent Peter Pan. In this horrifying version of Neverland, Tinkerbell is addicted to pixie dust that turns out to be heroin, the Lost Boys are trapped forever, and Peter Pan rules with cruel manipulation. Wendy must navigate this dangerous fantasy world to save her brother before he becomes another lost soul in Peter's collection.",
                genre="horror",
                year=2025,
                director="Scott Chambers",
                actors="Scott Chambers, Megan Placito, Kieron Elliott, Kit Smith",
                poster="https://upload.wikimedia.org/wikipedia/en/d/d7/Peter_Pan_Neverland_Nightmare_poster.jpg"
            ),
            Movie(
                title="Forrest Gump",
                description_short="The life story of a kind-hearted man from Alabama.",
                description_full="Forrest Gump is a 1994 American comedy-drama film directed by Robert Zemeckis and written by Eric Roth. It is based on the 1986 novel of the same name by Winston Groom. The film stars Tom Hanks as Forrest Gump, a slow-witted but kind-hearted man from Alabama who witnesses and unwittingly influences several defining historical events in the 20th century United States. The film depicts his experiences meeting historical figures, influencing popular culture, and experiencing firsthand some of the most memorable events of the late 20th century.",
                genre="drama",
                year=1994,
                director="Robert Zemeckis",
                actors="Tom Hanks, Robin Wright, Gary Sinise, Sally Field",
                poster="https://upload.wikimedia.org/wikipedia/en/6/67/Forrest_Gump_poster.jpg"
            ),
            Movie(
                title="Winnie-the-Pooh: Blood and Honey",
                description_short="After Christopher Robin abandons them, Pooh and Piglet embark on a bloody rampage.",
                description_full="Winnie-the-Pooh: Blood and Honey is a 2023 British independent slasher film written, produced, and directed by Rhys Frake-Waterfield. The plot follows Winnie-the-Pooh and Piglet, who have become feral and violent after being abandoned by Christopher Robin, who left for college. Now, they go on a murderous rampage in the Hundred Acre Wood. When a group of young women rent a cabin nearby, they become the targets of the bloodthirsty former stuffed animals in this horror reimagining of A.A. Milne's classic characters that have entered the public domain.",
                genre="horror",
                year=2023,
                director="Rhys Frake-Waterfield",
                actors="Craig David Dowsett, Chris Cordell, Nikolai Leon, Maria Taylor",
                poster="https://kappa.lol/z3L05k"
            ),
            Movie(
                title="Schindler's List",
                description_short="A German businessman saves Jewish lives during the Holocaust.",
                description_full="Schindler's List is a 1993 American epic historical drama film directed and produced by Steven Spielberg and written by Steven Zaillian. It is based on the 1982 novel Schindler's Ark by Australian novelist Thomas Keneally. The film follows Oskar Schindler, a German industrialist who saved more than a thousand mostly Polish-Jewish refugees from the Holocaust by employing them in his factories during World War II. It stars Liam Neeson as Schindler, Ralph Fiennes as SS officer Amon Göth, and Ben Kingsley as Schindler's Jewish accountant Itzhak Stern.",
                genre="drama",
                year=1993,
                director="Steven Spielberg",
                actors="Liam Neeson, Ben Kingsley, Ralph Fiennes, Caroline Goodall",
                poster="https://upload.wikimedia.org/wikipedia/en/3/38/Schindler%27s_List_movie.jpg"
            ),
            Movie(
                title="Deathgasm",
                description_short="Two teenage boys summon an ancient evil entity through black metal music.",
                description_full="Deathgasm is a 2015 New Zealand horror comedy film written and directed by Jason Lei Howden. The film follows Brodie, a heavy metal-obsessed teenager who moves to a small town and forms a band called Deathgasm with his new friend Dion. When they discover a mysterious piece of sheet music that summons a demonic force, they must use their metal knowledge and skills to save their town from destruction. The film combines extreme gore with comedic elements and serves as a love letter to heavy metal culture while parodying horror tropes.",
                genre="horror",
                year=2015,
                director="Jason Lei Howden",
                actors="Milo Cawthorne, James Blake, Kimberly Crossman, Sam Berkley",
                poster="https://upload.wikimedia.org/wikipedia/en/5/50/Deathgasm-poster.jpg"
            ),
            Movie(
                title="Fight Club",
                description_short="An office worker forms an underground fight club.",
                description_full="Fight Club is a 1999 American film directed by David Fincher and starring Brad Pitt, Edward Norton, and Helena Bonham Carter. It is based on the 1996 novel by Chuck Palahniuk. Norton plays the unnamed narrator, who is discontented with his white-collar job. He forms a fight club with soap maker Tyler Durden (Pitt), and becomes embroiled in a relationship with a mysterious woman, Marla Singer (Bonham Carter). The film's plot gradually reveals the complex relationship between the narrator and Tyler, leading to a shocking twist that recontextualizes the entire story.",
                genre="thriller",
                year=1999,
                director="David Fincher",
                actors="Brad Pitt, Edward Norton, Helena Bonham Carter, Meat Loaf",
                poster="https://upload.wikimedia.org/wikipedia/en/f/fc/Fight_Club_poster.jpg"
            ),
            Movie(
                title="Bambi: The Reckoning",
                description_short="A mother and son become hunted by a mutated, vengeful deer.",
                description_full="Bambi: The Reckoning is an upcoming 2025 horror film that reimagines the classic Disney character as a terrifying force of nature. After a mother and son survive a car accident in a remote forest, they soon discover they're being hunted by Bambi, a mutated and grief-stricken deer on a deadly rampage seeking revenge for the death of his mother. As they fight for survival, they uncover the dark truth behind the forest's transformation and the unnatural experiments that created this monstrous version of the beloved childhood character.",
                genre="horror",
                year=2025,
                director="Dan Allen",
                actors="Roxanne McKee, Tom Mulheron, Samira Sadeghi, Sam Smart",
                poster="https://upload.wikimedia.org/wikipedia/en/thumb/0/0b/Bambi_-_The_Reckoning_official_poster.jpg/250px-Bambi_-_The_Reckoning_official_poster.jpg"
            ),
            Movie(
                title="Interstellar",
                description_short="Researchers travel through a wormhole to save humanity.",
                description_full="Interstellar is a 2014 epic science fiction film directed by Christopher Nolan. Set in a dystopian future where humanity is struggling to survive, the film follows a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity. The film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. With groundbreaking visual effects and scientific accuracy supervised by physicist Kip Thorne, Interstellar explores themes of love, sacrifice, time dilation, and humanity's place in the universe across different dimensions and timelines.",
                genre="sci-fi",
                year=2014,
                director="Christopher Nolan",
                actors="Matthew McConaughey, Anne Hathaway, Jessica Chastain, Michael Caine",
                poster="https://upload.wikimedia.org/wikipedia/en/b/bc/Interstellar_film_poster.jpg"
            ),
            Movie(
                title="A Minecraft Movie",
                description_short="Four misfits are pulled into a cubic wonderland thriving on imagination.",
                description_full="A Minecraft Movie is an upcoming 2025 adventure comedy film based on the popular sandbox video game. The story follows four ordinary misfits who are suddenly pulled through a mysterious portal into the bizarre cubic wonderland of Minecraft. In this world that thrives on imagination and creativity, they must learn to master the rules of this strange new reality while embarking on an epic quest with an unexpected expert crafter. Together, they must battle hostile mobs, explore vast landscapes, and ultimately find a way back home while discovering the true power of teamwork and creativity.",
                genre="comedy",
                year=2025,
                director="Jared Hess",
                actors="Jack Black, Jason Momoa, Emma Myers, Danielle Brooks",
                poster="https://kappa.lol/H8000B"
            ),
            Movie(
                title="Jay and Silent Bob",
                description_short="Stoners Jay and Silent Bob set out to wreck a movie adaptation of their lives.",
                description_full="Jay and Silent Bob Strike Back is a 2001 American road comedy film written, directed, and produced by Kevin Smith, starring Smith and Jason Mewes. The film follows the titular characters Jay and Silent Bob as they travel from New Jersey to Hollywood to stop a film based on the Bluntman and Chronic comic book characters, who are in turn based on them. Along the way, they encounter numerous characters from Smith's View Askewniverse films and various celebrity cameos. The film serves as both a satire of Hollywood and a culmination of Smith's earlier works.",
                genre="comedy",
                year=2001,
                director="Kevin Smith",
                actors="Jason Mewes, Kevin Smith, Ben Affleck, Jeff Anderson",
                poster="https://upload.wikimedia.org/wikipedia/en/c/c5/Jay_and_Silent_Bob_Strike_Back_%28theatrical_poster%29.jpg"
            ),
            Movie(
                title="The Lighthouse",
                description_short="Two lighthouse keepers try to maintain their sanity on a remote island.",
                description_full="The Lighthouse is a 2019 psychological horror film directed by Robert Eggers. Shot in black and white with a nearly square aspect ratio, the film stars Willem Dafoe and Robert Pattinson as two lighthouse keepers who start to lose their sanity when a storm strands them on the remote New England island they inhabit in the 1890s. As the days pass, the two men' isolation and close quarters lead to tension, paranoia, and supernatural visions. The film explores themes of masculinity, isolation, and the thin line between reality and madness.",
                genre="horror",
                year=2019,
                director="Robert Eggers",
                actors="Willem Dafoe, Robert Pattinson, Valeriia Karaman",
                poster="https://kappa.lol/T2Vvr0"
            ),
            Movie(
                title="Winnie-the-Pooh: Blood and Honey 2",
                description_short="Pooh, Piglet, Owl, and Tigger take their fight to the town of Ashdown.",
                description_full="Winnie-the-Pooh: Blood and Honey 2 is a 2024 horror film and sequel to the 2023 film. No longer content to live in the shadows, Winnie-the-Pooh, Piglet, Owl, and Tigger take their bloody fight to the town of Ashdown, leaving a trail of death and destruction in their wake. As the body count rises, the townspeople must band together to survive against these twisted versions of the childhood characters. The film features improved production values, more characters from the Hundred Acre Wood, and expands the mythology of this horror universe while delivering even more brutal kills.",
                genre="horror",
                year=2024,
                director="Rhys Frake-Waterfield",
                actors="Scott Chambers, Ryan Oliva, Eddy MacKenzie, Lewis Santer",
                poster="https://kappa.lol/kx1LMq"
            ),
            Movie(
                title="остров пропавшего друга....",
                description_short="Двое друзей поехали на остров и один из них пропал....",
                description_full="Остров пропавшего друга - это психологический хоррор 2000 года режиссера Устюжа Каэру. История рассказывает о двух друзьях, которые решают отправиться на уединенный остров для отдыха, но вскоре один из них таинственным образом исчезает. Оставшийся друг начинает поиски, сталкиваясь с сверхъестественными явлениями и постепенно теряя грань между реальностью и безумием. Фильм исследует темы дружбы, предательства и страха перед неизвестностью в замкнутом пространстве, где некому помочь.",
                genre="horror",
                year=2000,
                director="Ustuj Kaeru",
                actors="Устюжанин, Гном, Каеру",
                poster="https://kappa.lol/yFTNE3"
            )
        ]
        
        for movie in movies:
            db.session.add(movie)
        
        db.session.commit()
        print(f"добавлено {len(movies)} фильмов")

if __name__ == '__main__':
    fill_movies()