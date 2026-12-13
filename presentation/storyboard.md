# Five-minute demo plan

Use footage from the room that produced the submitted commit. Keep the clock, active room name and sender visible. Hide credentials and unrelated conversations before recording. Verify the finished file on another machine.

| Elapsed | Picture | Narration and evidence |
|---|---|---|
| 0:00–0:25 | Start the released image offline and show a real input | State the task and the measured pass count. Distinguish skipped groups. |
| 0:25–0:55 | Show the single job and Planner's test map | Explain where the requirements came from and when the human stopped. |
| 0:55–1:35 | Cut between source and platform handoffs | Show one READY from each owner and the combined commit. |
| 1:35–2:25 | Follow one check from command to verdict | Read the failing test name and the next recipient. Use an actual failure if present. |
| 2:25–3:10 | Show the fix, tag and rerun | Match the hash and evidence. When the run had no failure, demonstrate the independent check instead. |
| 3:10–4:05 | Show Gatekeeper building the archive and testing offline | Make network flags, output, and release verdict legible. Identify any actual veto. |
| 4:05–4:40 | Room timeline and committed handover | State elapsed time, user turns, switches, skips and measured usage. |
| 4:40–4:55 | Repository and setup steps | Point to the run log, mandates, room export, license and start command. |

## Recording checklist

1. In macOS Screen & System Audio Recording, allow the recorder. Use a dedicated BAND window. Silence notifications, close unrelated rooms and exclude the menu bar.
2. Use Shift-Command-5 and record only the selected room area. Save the original privately. Test a short clip and check text at normal playback size.
3. Start before posting the job. Preserve continuous footage through the handover. Collect the room export and verify the last test and tag against Git.
4. Cut the presentation to the timeline above. Use real footage for the production run. Keep the practice replay labeled and out of the submission.
5. Encode and verify the edited file. Target under 300 MB and five minutes. Check size with wc and play the beginning, middle and end.

```sh
ffmpeg -i edited.mov -vf 'scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2' -c:v libx264 -pix_fmt yuv420p -b:v 5500k -maxrate 6500k -bufsize 11000k -c:a aac -b:a 128k -movflags +faststart demo.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 demo.mp4
ffmpeg -v error -xerror -i demo.mp4 -f null -
```
