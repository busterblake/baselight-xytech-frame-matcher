import csv


def intake():
    loc = []
    with open("workorder.txt", "r") as file:
        for line in file:
            if line.startswith("/"):
                loc.append(line.strip())
    return loc


def splitbasefile():
    with open("baselight.txt", "r") as file:
        line2 = []

        for line in file:
            parts = line.split()

            # turns the frame numbers from str into ints
            framenums = []
            for framenum in parts[1:]:
                framenums.append(int(framenum))

            # Keep each path with its frame list.
            line_data = {"location": parts[0], "framenums": framenums}
            line2.append(line_data)

    return line2


def work(workloc, splitbaes):

    # find shared paths
    found = False
    shared_base = ""

    basewords = splitbaes[0]["location"].split("/")
    basewords.remove(basewords[0])

    ans = []
    ansframes = []

    for word in workloc[0].split("/"):
        for j in basewords:
            if word == j and not found:
                found = True
                shared_base = (
                    workloc[0].split("/").index(word)
                )  # index in workloc where the word is

    for i in range(len(workloc)):
        path = "/" + "/".join(
            workloc[i].split("/")[shared_base:]
        )  # from shared base onwards
        for j in range(len(splitbaes)):
            # now check if the splitbaes has the same path
            path2 = "/".join(splitbaes[j]["location"].split("/"))
            if path in path2:
                # this means there is a matching path write to the CSV
                if ans.__contains__(workloc[i]):
                    temp = ans.index(workloc[i])
                    ansframes[temp].extend(splitbaes[j]["framenums"])

                else:
                    ans.append(workloc[i])
                    ansframes.append(splitbaes[j]["framenums"])
    writetocsv(ans, ansframes)


def writetocsv(text, frames):

    for i in range(len(text)):
        with open("frame_ranges.csv", "a", newline="") as file:
            writer = csv.writer(file)

            frames_cond = framecondesor(frames[i])
            frame_text = ", ".join(frames_cond)
            writer.writerow([text[i], frame_text])


def framecondesor(frames):

    condensed = []
    start = frames[0]
    end = frames[0]

    for i in range(1, len(frames)):
        if frames[i] == end + 1:
            end = frames[i]
        else:
            if start == end:
                condensed.append(str(start))
            else:
                condensed.append(str(start) + "-" + str(end))

            start = frames[i]
            end = frames[i]

    if start == end:
        condensed.append(str(start))
    else:
        condensed.append(str(start) + "-" + str(end))

    return condensed


workloc = intake()
splitbaes = splitbasefile()

# cleans file each run
with open("frame_ranges.csv", "w") as file:
    pass

work(workloc, splitbaes)
