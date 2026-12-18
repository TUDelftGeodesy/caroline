import datetime as dt
import os
import shutil
import sys
import zipfile

import requests

from caroline.config import get_config

CONFIG = get_config()


def fetch_url_contextual_data(url: str, binary: bool = False) -> list[str] | bytes:
    """Retrieve contextual data from a URL over the internet.

    Text content is split into lines and stripped of spurious whitespace.
    Binary content is returned without modification.

    Parameters
    ----------
    url: str
        The link to the website containing the contextual data.
    binary: bool
        Whether to return the content as binary data.

    Returns
    -------
    list[str] | bytes
        List containing the contents of the URL in strings, one entry
        per line, or the raw binary contents.
    """
    data = requests.get(url)

    if 400 <= data.status_code <= 599:
        raise ValueError(f"Please check your input url, received error code {data.status_code} for URL: {url}")
    if 300 <= data.status_code <= 399:
        raise ValueError(f"Please check your input url, received redirect code {data.status_code} for URL: {url}")

    if binary:
        return data.content

    contents = data.text
    content_lines = [c.strip() for c in contents.split("\n")]
    return content_lines


def update_contextual_data(verbose: bool) -> None:
    """Update the contextual data as defined in `config/contextual-data-definitions.yaml`.

    Parameters
    ----------
    verbose: bool
        Whether or not to print updates to stdout.
    """
    contextual_data_definitions = get_config(
        f"{CONFIG['CAROLINE_INSTALL_DIRECTORY']}/config/contextual-data-definitions.yaml",
        flatten=False,
    )

    timestamp = dt.datetime.now().strftime("%Y%m%d")

    for definition, settings in contextual_data_definitions.items():
        if verbose:
            print(f"Starting {definition} update...", flush=True)

        directory = f"{CONFIG['CAROLINE_CONTEXTUAL_DATA_DIRECTORY']}/{definition}"
        os.makedirs(directory, exist_ok=True)

        if "url" not in settings:
            raise ValueError(f"Unhandled contextual data mode! Got keys {settings.keys()}")

        output_format = settings["output-format"]
        binary = output_format == "zip"

        if "array-values" in settings:
            downloads = [(f"{definition}-{value}", settings["url"].format(value)) for value in settings["array-values"]]
        else:
            downloads = [(definition, settings["url"])]

        for name, url in downloads:
            if verbose and "array-values" in settings:
                print(f"Starting {name} update...", flush=True)

            data = fetch_url_contextual_data(url, binary=binary)

            output_file = f"{directory}/{name}-{timestamp}.{output_format}"
            link_file = f"{directory}/{name}-latest.{output_format}"

            # Write the downloaded data.
            if binary:
                with open(output_file, "wb") as f:
                    f.write(data)
            else:
                with open(output_file, "w") as f:
                    for line in data:
                        f.write(f"{line}\n")

            # Extract ZIP archives if requested.
            if binary and settings.get("do-unzip", False) is True:
                extension = settings["unzipped-file-extension"]

                unzipped_file = f"{output_file.removesuffix('.zip')}.{extension}"
                unzipped_link = f"{link_file.removesuffix('.zip')}.{extension}"

                with zipfile.ZipFile(output_file, "r") as archive:
                    members = [member for member in archive.infolist() if not member.is_dir()]

                    if len(members) != 1:
                        raise ValueError(f"Expected exactly one file in {output_file}, but found {len(members)}.")

                    with archive.open(members[0]) as source:
                        with open(unzipped_file, "wb") as destination:
                            shutil.copyfileobj(source, destination)

                # Update the symbolic link to the extracted file.
                if os.path.lexists(unzipped_link):
                    os.unlink(unzipped_link)

                os.symlink(os.path.abspath(unzipped_file), unzipped_link)

            # Update the symbolic link to the downloaded file.
            if os.path.lexists(link_file):
                os.unlink(link_file)

            os.symlink(os.path.abspath(output_file), link_file)

        if verbose:
            print(f"Finished {definition} update!", flush=True)


if __name__ == "__main__":
    verbose = False

    argv = sys.argv

    if len(argv) == 2:
        if argv[1] == "verbose":
            verbose = True

    update_contextual_data(verbose)
