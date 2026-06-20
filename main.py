# Import the Flask application class, html template renderer, and abort function to raise HTTP errors
from flask import Flask, render_template, abort
# Import the custom Post class representing each blog post structure
from post import Post
# Import requests module to perform HTTP requests to retrieve external JSON post data
import requests

# Predefined list of fallback post dictionaries to serve if the external API request fails
FALLBACK_POSTS = [
    {
        "id": 1,
        "title": "The Life of Cactus",
        "subtitle": "Who knew that cacti lived such interesting lives.",
        "body": "Nori grape silver beet broccoli kombu beet greens fava bean potato quandong celery. Bunya nuts black-eyed pea prairie turnip leek lentil turnip greens parsnip. Sea lettuce lettuce water chestnut eggplant winter purslane fennel azuki bean earthnut pea sierra leone bologi leek soko chicory celtuce parsley jícama salsify."
    },
    {
        "id": 2,
        "title": "Top 15 Things to do When You are Bored",
        "subtitle": "Are you bored? Don't know what to do? Try these top 15 activities.",
        "body": "Chase ball of string eat plants, meow, and throw up because I ate plants going to catch the red dot today going to catch the red dot today. I could pee on this if I had the energy. Chew iPad power cord steal the warm chair right after you get up for purr for no reason leave hair everywhere, decide to want nothing to do with my owner today."
    },
    {
        "id": 3,
        "title": "Introduction to Intermittent Fasting",
        "subtitle": "Learn about the newest health craze.",
        "body": "Cupcake ipsum dolor. Sit amet marshmallow topping cheesecake muffin. Halvah croissant candy canes bonbon candy. Apple pie jelly beans topping carrot cake danish tart cake cheesecake. Muffin danish chocolate soufflé pastry icing bonbon oat cake. Powder cake jujubes oat cake. Lemon drops tootsie roll marshmallow halvah carrot cake."
    }
]

# Define a function to load post data dynamically
def load_posts():
    # Set the external API endpoint url to fetch the blog posts JSON data
    url = "https://api.npoint.io/c790b4d5cab58020d391"
    try:
        # Send a GET request to the API with a 5-second timeout
        response = requests.get(url, timeout=5)
        # Raise an exception for HTTP errors (like 404, 500 etc)
        response.raise_for_status()
        # Parse the JSON response body
        data = response.json()
        
        # Verify if the returned JSON data structure is a list
        if isinstance(data, list):
            # Initialize an empty list to store Post class objects
            post_list = []
            # Loop through each post item in the fetched list
            for item in data:
                # Ensure the post dictionary has all the required keys
                if all(key in item for key in ("id", "title", "subtitle", "body")):
                    # Instantiate a Post object and add it to our list
                    post_list.append(Post(item["id"], item["title"], item["subtitle"], item["body"]))
            # If the list is populated successfully, return it
            if post_list:
                return post_list
    except Exception as e:
        # Print the error message to standard output for debugging purposes
        print(f"Error fetching API data ({e}). Falling back to local data.")
    
    # Fall back to returning Post instances constructed from the local hardcoded fallback dictionary list
    return [Post(item["id"], item["title"], item["subtitle"], item["body"]) for item in FALLBACK_POSTS]

# Initialize the Flask application instance
app = Flask(__name__)


# Bind the index page URL ('/') to the get_all_posts view function
@app.route('/')
def get_all_posts():
    # Render and return the index.html template, passing in the dynamically loaded posts list
    return render_template("index.html", all_posts=load_posts())


# Bind specific post detail page URLs ('/post/<id>') to the show_post view function
@app.route("/post/<int:index>")
def show_post(index):
    # Retrieve the list of Post objects
    post_objects = load_posts()
    # Initialize a variable to track the requested Post object
    requested_post = None
    # Iterate through the blog posts list to find the matching ID
    for blog_post in post_objects:
        # Check if the current post's ID matches the requested integer index
        if blog_post.id == index:
            # Set the matched post object
            requested_post = blog_post
    # If no post with the requested ID is found in the list, raise a 404 error
    if requested_post is None:
        abort(404)
    # Render and return the post.html template, passing in the selected post object
    return render_template("post.html", post=requested_post)


# Execute the script directly to start the web application
if __name__ == "__main__":
    # Start the Flask web server in debug mode for active development
    app.run(debug=True)




