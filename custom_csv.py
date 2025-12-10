"""
custom_csv.py

Custom CSV reader and writer implementation.

- CustomCsvReader: streaming CSV reader implemented as an iterator
- CustomCsvWriter: CSV writer that escapes and quotes fields as needed
"""

from typing import List, Iterable, Optional, TextIO


class CustomCsvReader:
    """
    Custom CSV reader that works as an iterator.

    Features:
    - Comma-separated fields (configurable delimiter).
    - Fields may be enclosed in double quotes.
    - Escaped double quotes inside quoted fields ("") -> ".
    - Newlines allowed inside quoted fields.
    - Streaming: processes the file incrementally, does not load entire file.
    """

    def __init__(self, file_obj: TextIO, delimiter: str = ",") -> None:
        """
        Initialize the reader.

        :param file_obj: Open text file object to read from.
        :param delimiter: Field delimiter, default is comma.
        """
        self.file_obj = file_obj
        self.delimiter = delimiter
        self._buffer: str = ""
        self._eof: bool = False

    def __iter__(self) -> "CustomCsvReader":
        return self

    def __next__(self) -> List[str]:
        """
        Parse and return the next row as a list of strings.
        Raises StopIteration at end of file.
        """
        in_quotes = False
        field_chars: List[str] = []
        row: List[str] = []

        while True:
            # Refill buffer if empty and file not yet exhausted
            if not self._buffer and not self._eof:
                chunk = self.file_obj.read(4096)
                if chunk == "":
                    self._eof = True
                else:
                    self._buffer = chunk

            # If EOF and nothing left to parse
            if self._eof and not self._buffer:
                # Return last partial row if any fields accumulated
                if field_chars or row:
                    row.append("".join(field_chars))
                    return row
                raise StopIteration

            ch = self._buffer[0]
            self._buffer = self._buffer[1:]

            if in_quotes:
                # We are inside a quoted field
                if ch == '"':
                    # Peek next char to check for escaped quote
                    if self._buffer.startswith('"'):
                        # Escaped quote -> add one " to field
                        field_chars.append('"')
                        # Consume the second quote
                        self._buffer = self._buffer[1:]
                    else:
                        # End of quoted field
                        in_quotes = False
                else:
                    field_chars.append(ch)
            else:
                # We are NOT inside a quoted field
                if ch == '"':
                    in_quotes = True
                elif ch == self.delimiter:
                    # End of field
                    row.append("".join(field_chars))
                    field_chars = []
                elif ch == "\n":
                    # End of line (Unix)
                    row.append("".join(field_chars))
                    return row
                elif ch == "\r":
                    # Possible Windows-style \r\n
                    if self._buffer.startswith("\n"):
                        self._buffer = self._buffer[1:]
                    row.append("".join(field_chars))
                    return row
                else:
                    field_chars.append(ch)


class CustomCsvWriter:
    """
    Custom CSV writer.

    Features:
    - Writes rows (list of lists) to a CSV file.
    - Automatically quotes fields that contain:
      - delimiter
      - double quote
      - newline
    - Escapes embedded double quotes by doubling them ("").
    """

    def __init__(
        self,
        file_obj: TextIO,
        delimiter: str = ",",
        newline: str = "\n",
    ) -> None:
        """
        Initialize the writer.

        :param file_obj: Open text file object to write into.
        :param delimiter: Field delimiter, default is comma.
        :param newline: Line terminator, default is '\n'.
        """
        self.file_obj = file_obj
        self.delimiter = delimiter
        self.newline = newline

    def _format_field(self, field: Optional[object]) -> str:
        """
        Format a single field for CSV output.

        - Converts None to empty string.
        - Quotes and escapes field if necessary.
        """
        if field is None:
            field_str = ""
        else:
            field_str = str(field)

        needs_quote = (
            self.delimiter in field_str
            or '"' in field_str
            or "\n" in field_str
            or "\r" in field_str
        )

        if needs_quote:
            # Escape internal quotes
            field_str = field_str.replace('"', '""')
            # Wrap with quotes
            field_str = f'"{field_str}"'

        return field_str

    def write_row(self, row: Iterable[object]) -> None:
        """
        Write a single CSV row.

        :param row: Iterable of fields.
        """
        formatted_fields = [self._format_field(field) for field in row]
        line = self.delimiter.join(formatted_fields) + self.newline
        self.file_obj.write(line)

    def write_rows(self, rows: Iterable[Iterable[object]]) -> None:
        """
        Write multiple rows to the CSV file.

        :param rows: Iterable of row iterables.
        """
        for row in rows:
            self.write_row(row)


if __name__ == "__main__":
    # Small manual sanity test.
    sample_data = [
        ["simple", "row"],
        ["with,comma", "normal"],
        ['quote " inside', "ok"],
        ["multi\nline", "field"],
    ]

    print("Writing test_custom.csv with CustomCsvWriter...")
    with open("test_custom.csv", "w", encoding="utf-8", newline="") as f_out:
        writer = CustomCsvWriter(f_out)
        writer.write_rows(sample_data)

    print("Reading test_custom.csv with CustomCsvReader...")
    with open("test_custom.csv", "r", encoding="utf-8", newline="") as f_in:
        reader = CustomCsvReader(f_in)
        for r in reader:
            print(r)
