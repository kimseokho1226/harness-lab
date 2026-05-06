from crew import BlogWritingCrew


if __name__ == "__main__":
    result = BlogWritingCrew(topic="Git branch basics for beginners").run()
    print(result)
