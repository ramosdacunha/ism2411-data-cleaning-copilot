# Reflection on Data Cleaning Project

## What GitHub Copilot Generated
I used GitHub Copilot to help generate at least two functions in my script: 
`clean_column_names` and `handle_missing_values`. I prompted Copilot with comments describing what I wanted each function to do, and it suggested code that handled column renaming, whitespace trimming, and filling missing values.

## What I Modified
I made several changes to Copilot’s suggestions:
- Renamed variables to be more descriptive (e.g., `df` remained, but column names standardized to lowercase underscores).  
- Added additional cleaning steps like `strip_text_columns` to remove extra spaces in product and category names.  
- Added `remove_invalid_rows` to remove negative or zero values in quantity or price.  
These changes were necessary to make the code fit the project requirements and ensure the cleaned data is consistent.

## What I Learned
I learned how to clean messy CSV data in Python using pandas, including:
- Renaming columns, trimming text, handling missing values, and removing invalid rows.  
- How to safely use Copilot as a tool: it can generate code quickly, but it requires review and modifications to fit your exact project needs.  
- How to structure a small, professional GitHub project with raw and processed data folders.

Overall, this project helped me understand both Python data cleaning and responsible AI-assisted coding.
