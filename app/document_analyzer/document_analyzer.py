import uuid

from app.models.document_models import Document, DocumentSection


class DocumentAnalyzer:

    def analyze(self, filename: str, text: str) -> Document:

        sections = []

        current_title = None
        current_content = []

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            # Simple heading detection
            if len(line) <= 60 and "." not in line:

                # Save previous section
                if current_title is not None:
                    sections.append(
                        DocumentSection(
                            id=str(uuid.uuid4()),
                            title=current_title,
                            content="\n".join(current_content),
                            page_number=1
                        )
                    )

                current_title = line
                current_content = []

            else:
                current_content.append(line)

        # Save last section
        if current_title is not None:
            sections.append(
                DocumentSection(
                    id=str(uuid.uuid4()),
                    title=current_title,
                    content="\n".join(current_content),
                    page_number=1
                )
            )

        return Document(
            filename=filename,
            sections=sections
        )