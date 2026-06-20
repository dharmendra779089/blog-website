# Define a Post class to represent a single blog post object
class Post:
    # Initialize the Post object with id, title, subtitle, and body properties
    def __init__(self, post_id, title, subtitle, body):
        # Set the post's unique identifier
        self.id = post_id
        # Set the post's main title
        self.title = title
        # Set the post's subtitle or summary
        self.subtitle = subtitle
        # Set the main text body of the blog post
        self.body = body

