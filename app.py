import os
import streamlit as st
from datetime import datetime
from google import genai
from dotenv import load_dotenv
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
model="gemini-flash-latest"
def analyze_product(product_name):
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    system_prompt = f"You are a senior product analyst which analyses the reports. Analyze the product '{product_name}' and create your pratical and analytical reports and provide insights. ."
    user_prompt = f"""Please provide a detailed analysis of the product '{product_name}' and current month is {current_date}. Include key metrics, trends, and any relevant insights that can help in making informed decisions.
    Cover the following in one flowing, well-organized report (use Markdown headings and bullet points where helpful):
    -   Market demand and ideal customer profile.
    -   Marketing strategies to reach the widest possible audience (at least 5 points).
    -   Technology and manufacturing feasibility/key requirements (at least 5 points).
    -   Business model: scalability and revenue streams (at least 5 points).
    -  A concise business plan, goals, and launch timeline.
    Keep it insightful and actionable.
    """
    prompt = f"""
    {system_prompt}
    {user_prompt}
    """
    response=client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response.text

def main():
    # This creates the main function - the starting point of the app.
    st.title("Product Analysis Dashboard")
    # Display a big title at the top of the webpage that says "Product Analysis Dashboard"

    # Light custom CSS for readability
    st.markdown(
        # This lets us add custom styling (design/formatting) to make the webpage look better.
        """
        <style>
        .reportview-container { max-width: 1200px; padding-top: 2rem; }
        # Make the container (box) not too wide, and add some space at the top.

        h3 { color: #1f77b4; margin-top: 1rem; }
        # Make all headings blue and add space above them.

        .stExpander { border: 1px solid #f0f2f6; border-radius: 4px; margin-bottom: 1rem; }
        # Put a border around expandable sections and add space below them.

        .stMarkdown { line-height: 1.6; }
        # Add more space between lines of text so it's easier to read.

        </style>
        """,
        unsafe_allow_html=True,
    )
    # End of the design code.

    product_name = st.text_input("Enter the product name you want to analyze:", "")
    # Create a text box where users can type in the product name they want to analyze. Start with it empty ("").

    if st.button("Analyze Product"):
        # Create a button that says "Analyze Product". If the user clicks it, do the following:
        if not product_name:
            # Check: Did the user actually type a product name?
            st.error("Please enter a product name before starting the analysis.")
            # If no product name was entered, show an error message.

        else:
            # If they DID enter a product name, continue:
            loading_placeholder = st.empty()
            # Create an empty space where we'll show a loading message.

            loading_placeholder.info(f"Starting analysis for '{product_name}'... Please wait.")
            # Show a message saying "Starting analysis for [product name]... Please wait."

            try:
                # Try to do the following (and catch any errors if they happen):
                with st.spinner("Analyzing product... This may take a few moments."):
                    # Show a loading spinner (spinning circle) and display the message "Analyzing product... This may take a few moments."
                    report = analyze_product(product_name)
                    # Call the analyze_product function to get the ChatGPT analysis, and save it in a variable called "report".

                loading_placeholder.empty()
                # Clear the "Starting analysis..." message.

                st.subheader("Analysis Results")
                # Show a subheading that says "Analysis Results"

                with st.expander(f"Report: {product_name}", expanded=True):
                    # Create a box that can be expanded/collapsed with the title "Report: [product name]", and have it open by default.
                    st.markdown(report)
                    # Display the report (the analysis from ChatGPT) inside this box.

            except Exception as e:
                # If there was an error anywhere in the try block above, catch it here:
                loading_placeholder.empty()
                # Clear the "Starting analysis..." message.

                st.error(f"An error occurred: {str(e)}")
                # Show an error message telling the user what went wrong.


if __name__ == "__main__":
    # This checks: "Is this program being run directly (not imported from somewhere else)?"
    main()
    # If yes, then run the main() function to start the app.


