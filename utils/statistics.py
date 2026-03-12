class Canvas:
    def table(self, data, headers):
        # Find the exact maximum length for the "Name" column (from data)
        name_width = max(len(row[0]) for row in data) if data else len(headers[0])

        # Find the exact maximum length for stats columns (from headers, excluding "Name")
        stat_width = max(len(str(h)) for h in headers[1:])  # Longest header like "Avg Damage Taken"

        # Total number of columns
        num_cols = len(headers)

        # Print the table with exact widths
        print("\n" + "-" * (name_width + 3 + (stat_width + 3) * (num_cols - 1) - 1))
        print(" | ".join(f"{h:<{name_width if i == 0 else stat_width}}" for i, h in enumerate(headers)))
        print("-" * (name_width + 3 + (stat_width + 3) * (num_cols - 1) - 1))
        for row in data:
            print(" | ".join(f"{str(x):<{name_width if i == 0 else stat_width}}" for i, x in enumerate(row)))
        print("-" * (name_width + 3 + (stat_width + 3) * (num_cols - 1) - 1))
