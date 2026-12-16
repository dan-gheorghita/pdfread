# Import the PdfReader class from the pypdf library
from pypdf import PdfReader

# Create a PdfReader object and open the specified PDF file
reader = PdfReader("meetingminutes.pdf")

# Access the first page (index 0) from the reader's pages list
page = reader.pages[0]

# Extract and print the text content from the first page
print(page.extract_text())