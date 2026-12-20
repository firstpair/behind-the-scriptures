# The machine in the next room

A few messages from the beginning of the work have the compressed drama of a telegram.

```text
names: lang_items
names: driver
names: cli
names: bootstrap
MIR: 2679 batches
```

Alexy wanted to know how much longer the build would take. The answer would have been a good deal more accurate if the last line had said how many of those batches were finished.

In [the script that printed the line](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/reference/stage0/stage0.sh#L153), the compiler bootstrap had collected the named items. A calculation divided them into batches for translation to the intermediate representation called MIR. The script counted the boundaries and subtracted one. It was announcing the size of the job.

Later came the messages about compiling `libc` and `autocfg`, then a finish for an optimised release profile in 63 minutes and six seconds. A wonderfully precise measurement of the Cargo build that had just ended. We would have been quite wrong to label it “time to translate the Bible”.

There is a recurrent difficulty about watching formal work from a distance. Every programme along the way is entitled to print the word *finished*. You have to know which programme has just spoken.

## Do we need the big container?

Rattle, released by Anthropic as a research preview, is a Rust-like programming language. AnTT is its proof assistant. We had built the tools for one undertaking and found ourselves wanting a particular part of them for another. The question came early. Would every Bible run have to live in the Rattle build container?

The arrangement we settled on had three ordinary names.

- **rattle-build** knew how to build the compiler and tools.
- **antt-verify** worked on the Bible sources.
- **antt-talmud** worked on the Talmud sources.

The Mac held the working copies. Colima supplied Linux in a virtual machine. Docker containers shared the resources of that machine. Giving a second worker a name and a memory limit did not conjure up a second computer.

The distinction mattered when we moved from Debian 12 to Debian 13.8, Trixie. The compiler checkout on the Mac could survive the replacement of a container quite happily. The Rust toolchains and some proof tools had been installed *inside* the older container. It would have been possible to preserve every line of the checkout and still lose the means of using it.

We tried the replacement before giving it the old name. A fresh bootstrap would have cleared existing stages. We wanted to know whether we could continue with the compiler already built. Its file digest and the digest of the AnTT executable agreed across the move. We also tried asking the tools to do things.

One small programme copied its input. A histogram test exercised all 256 bins. A separate proof trial checked 4,378 items in each kernel. A mathematical example from *Rattle Eats Rust* checked 3,592, with native natural-number operations enabled. These tests looked at different parts of the installation. Checking that the `cat` example copied a file gave us a particularly modest piece of confidence about a very expensive machine.

Then we took a small sample from the Bible. Zephaniah, a lakeside agreement and a Nile agreement gave us seventeen targets, including material that crosses into the Talmud. On the clean trial we kept, 279 declarations passed. Each kernel checked 4,715 items. The recorded checking time was 15.3 seconds. This was a much more useful test of the new worker than its ability to print a version string.

With the tools installed, that worker could continue while the build container was idle. It had a read-only Lean toolchain, a writable volume for work, and no network. It could read the snapshots the Mac supplied. The live directories in which the authors were editing the Bible were outside its reach.

## “Copying to the Mac from where?”

An excellent question, since the whole contraption was already on the Mac.

Imagine that you open a file in an editor on the host. Save it. Now put an immutable copy of the selected sources in a tar archive. Let the Linux worker read that archive and produce a directory of compiled objects, translated modules and proof reports in its Docker volume. Go back to the editor. Where would you open the new proof?

It has no ordinary pathname in the checkout yet. The worker’s name for the file begins in its own data volume. The editor’s name for the released proof will begin in a Git repository. In between, we kept an area on the host in which to assemble and inspect the results.

The trip out carried a snapshot with a list of digests. The trip back carried a batch archive and a receipt. We checked the digest after the return journey, while we still had a second copy. Both journeys could take place with the machine disconnected from the world.

This separation also meant that a Linux compilation could start with a clean set of objects while an audit on the Mac was still reading its own. Lean objects can be expensive to make. For an experiment about the reliability of a translation, borrowing whichever object happens to be lying around is an alarming economy.

## Isaiah cannot be opened

One day the reader failed at a file called *IsaiahGlory*. The line of the log worth keeping is short.

```text
OSError: [Errno 23] Too many open files in system
```

This failure occurred while the host programme was opening a source file to compute its digest. The very act of deciding which version to verify had become impossible. Isaiah was simply the book at which the reader next reached for a file.

A file descriptor is a handle to something an operating system has opened. A process can run out of its own allowance. The system can also run out of entries across processes. The diagnostic here reported the latter. A virtual machine sharing host directories can give the host work on behalf of many guest operations. A server, an editor and a build can be competing for resources even when their windows never touch.

The exception identifies the failed request. It supplies no reliable division of responsibility among all the processes on the machine. We could not derive a count of open Bibles from a count of handles.

The conversation about reclaiming resources came with an important correction. Other scheduled jobs still had to work. A tidy machine on which the next edition failed to appear would be a peculiar success. We needed specific remedies whose effects we could inspect.

For the source reader, we added a retry for both kinds of file-table exhaustion. Delay briefly. Start the **whole scan** again. Increase the wait up to a ceiling. At a dispatch boundary put a time limit on waiting, so that a worker deprived of a current answer can stand down and reconcile its archives later.

Why start the whole scan again? Because while Isaiah was waiting, somebody might have changed Genesis. Keeping the first half of an hour-old list and appending the second half of a fresh one would make a new book that nobody remembered writing.

## A different kind of full

Later, 1,931 files in the quotation run’s statement directory occupied about 3.4 GiB. The reports included definitions needed to read the statements. Some of those definitions appear again and again. The directory eventually belonged to a job that produced an archive of about 865 MiB after compression, including its other materials.

Here the scarce resource was storage. Waiting for a file handle to become available could do very little for us. We identified 26 superseded Bible compilation caches containing disposable Lean objects and their stamps. We retained the active and immediately preceding caches, the source snapshots and the proof archives. The change in available space during the operation was about 13 GiB.

We had now seen three quite different kinds of running out. The operating system could refuse a handle. A volume could fill with correct evidence. A proof task could meet its own memory or step allowance. Only the third was much interested in the mathematics of a pot lid.
