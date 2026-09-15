import requests
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Movie Explorer",
    page_icon="🎬",
    layout="wide"
)


# --------------------------------------------------
# API CONFIGURATION
# --------------------------------------------------

try:
    API_KEY = st.secrets["OMDB_API_KEY"]
except KeyError:
    st.error(
        "OMDb API key not found. "
        "Please add OMDB_API_KEY to .streamlit/secrets.toml"
    )
    st.stop()


API_URL = "https://www.omdbapi.com/"


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #666666;
        margin-bottom: 30px;
    }

    .movie-title {
        font-size: 32px;
        font-weight: 700;
    }

    .rating {
        font-size: 22px;
        font-weight: 600;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🎬 Movie Explorer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Search, discover and explore movies'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# SEARCH SECTION
# --------------------------------------------------

st.subheader("🔎 Search for a Movie")

search_col, button_col = st.columns([5, 1])

with search_col:

    movie_name = st.text_input(
        "Movie title",
        placeholder="e.g. Interstellar, Inception, Titanic...",
        label_visibility="collapsed"
    )

with button_col:

    search_button = st.button(
        "🔍 Search",
        use_container_width=True
    )


# --------------------------------------------------
# API FUNCTION — SEARCH MOVIES
# --------------------------------------------------

def search_movies(movie_title):
    """Search for movies using the OMDb API."""

    params = {
        "apikey": API_KEY,
        "s": movie_title,
        "type": "movie"
    }

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.RequestException:

        return None


# --------------------------------------------------
# API FUNCTION — GET MOVIE DETAILS
# --------------------------------------------------

def get_movie_details(movie_title):
    """Get detailed information about a movie."""

    params = {
        "apikey": API_KEY,
        "t": movie_title,
        "plot": "full",
        "type": "movie"
    }

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.RequestException:

        return None


# --------------------------------------------------
# SEARCH PROCESS
# --------------------------------------------------

if search_button:

    if not movie_name.strip():

        st.warning(
            "Please enter a movie name before searching."
        )

    else:

        with st.spinner("Searching for movies..."):

            search_data = search_movies(
                movie_name.strip()
            )

        if search_data is None:

            st.error(
                "Unable to connect to the movie service. "
                "Please check your internet connection."
            )

        elif search_data.get("Response") == "False":

            st.error(
                search_data.get(
                    "Error",
                    "Movie not found."
                )
            )

        else:

            results = search_data.get(
                "Search",
                []
            )

            st.session_state["movie_results"] = results

            # Clear previously selected movie
            if "selected_movie" in st.session_state:
                del st.session_state["selected_movie"]


# --------------------------------------------------
# SEARCH RESULTS
# --------------------------------------------------

if "movie_results" in st.session_state:

    results = st.session_state["movie_results"]

    st.subheader("🎞️ Search Results")

    if len(results) == 0:

        st.info("No movies found.")

    else:

        for index, movie in enumerate(results):

            poster = movie.get("Poster")

            if poster == "N/A":
                poster = None

            col1, col2, col3 = st.columns(
                [1, 4, 1]
            )

            with col1:

                if poster:

                    st.image(
                        poster,
                        width=100
                    )

                else:

                    st.write("🖼️")
            
            with col2:

                st.markdown(
                    f"### {movie.get('Title', 'Unknown')}"
                )

                st.write(
                    f"📅 **Year:** "
                    f"{movie.get('Year', 'N/A')}"
                )

                st.write(
                    f"🎬 **Type:** "
                    f"{movie.get('Type', 'N/A').title()}"
                )

            with col3:

                if st.button(
                    "View Details",
                    key=f"details_{index}"
                ):

                    st.session_state[
                        "selected_movie"
                    ] = movie.get("Title")

                    # Remove search results after selection
                    st.session_state.pop(
                        "movie_results",
                        None
                    )

                    st.rerun()

            st.divider()


# --------------------------------------------------
# MOVIE DETAILS
# --------------------------------------------------

if "selected_movie" in st.session_state:

    selected_movie = st.session_state[
        "selected_movie"
    ]

    with st.spinner("Loading movie details..."):

        movie_data = get_movie_details(
            selected_movie
        )

    if movie_data is None:

        st.error(
            "Unable to retrieve movie details."
        )

    elif movie_data.get("Response") == "False":

        st.error(
            movie_data.get(
                "Error",
                "Movie details not found."
            )
        )

    else:

        st.divider()

        st.subheader("🎬 Movie Details")

        poster = movie_data.get("Poster")

        if poster == "N/A":
            poster = None

        poster_col, info_col = st.columns(
            [1, 2]
        )

        # ------------------------------------------
        # POSTER
        # ------------------------------------------

        with poster_col:

            if poster:

                st.image(
                    poster,
                    width=300
                )

            else:

                st.info(
                    "Poster not available."
                )

        # ------------------------------------------
        # BASIC INFORMATION
        # ------------------------------------------

        with info_col:

            st.markdown(
                f'<div class="movie-title">'
                f'{movie_data.get("Title", "N/A")}'
                f'</div>',
                unsafe_allow_html=True
            )

            st.write("")

            rating = movie_data.get(
                "imdbRating",
                "N/A"
            )

            if rating != "N/A":

                st.markdown(
                    f'<div class="rating">'
                    f'⭐ {rating}/10 IMDb'
                    f'</div>',
                    unsafe_allow_html=True
                )

            st.write("")

            st.write(
                f"📅 **Year:** "
                f"{movie_data.get('Year', 'N/A')}"
            )

            st.write(
                f"🎭 **Genre:** "
                f"{movie_data.get('Genre', 'N/A')}"
            )

            st.write(
                f"⏱️ **Runtime:** "
                f"{movie_data.get('Runtime', 'N/A')}"
            )

            st.write(
                f"🌍 **Country:** "
                f"{movie_data.get('Country', 'N/A')}"
            )

            st.write(
                f"🎬 **Director:** "
                f"{movie_data.get('Director', 'N/A')}"
            )

            st.write(
                f"👥 **Actors:** "
                f"{movie_data.get('Actors', 'N/A')}"
            )

        # ------------------------------------------
        # PLOT
        # ------------------------------------------

        st.subheader("📝 Plot")

        st.write(
            movie_data.get(
                "Plot",
                "Plot information is not available."
            )
        )

        # ------------------------------------------
        # AWARDS
        # ------------------------------------------

        awards = movie_data.get(
            "Awards",
            "N/A"
        )

        if awards != "N/A":

            st.subheader("🏆 Awards")

            st.write(awards)

        # ------------------------------------------
        # ADDITIONAL RATINGS
        # ------------------------------------------

        ratings = movie_data.get(
            "Ratings",
            []
        )

        if ratings:

            st.subheader("⭐ Ratings")

            for rating in ratings:

                source = rating.get(
                    "Source",
                    "Unknown"
                )

                value = rating.get(
                    "Value",
                    "N/A"
                )

                st.write(
                    f"**{source}:** {value}"
                )

        # ------------------------------------------
        # SEARCH AGAIN
        # ------------------------------------------

        st.divider()

        if st.button("🔎 Search Another Movie"):

            st.session_state.pop(
                "selected_movie",
                None
            )

            st.rerun()