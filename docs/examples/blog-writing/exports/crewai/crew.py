from dataclasses import dataclass


@dataclass
class BlogWritingCrew:
    topic: str

    def run(self) -> str:
        return (
            "Run order: research -> structure -> draft -> review. "
            f"Topic: {self.topic}"
        )
