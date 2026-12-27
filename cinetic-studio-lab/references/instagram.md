# Instagram publishing — what works, what fails

Account: **@latent_arch** (`instagram_wird-bath`, IG user id `30033512013005479`, Creator).
Quota: 50 posts per 24 h. One publish used at the time of writing.

## Steps

1. **Public file URL.** The Reels container needs a `video_url` that Meta can fetch, or a `video_file` with an `s3key` from an earlier download action. We have a local file, so upload it to a temp host and use `video_url`:

   ```sh
   curl -sS -F "reqtype=fileupload" -F "fileToUpload=@<dir>/<name>.mp4" https://catbox.moe/user/api.php
   # -> https://files.catbox.moe/xxxxx.mp4
   curl -sS -r 0-99 -o /dev/null -w "%{http_code} %{size_download}\n" <url>   # expect 206 100
   ```

   A `HEAD` on catbox returns `Content-Length: 0`; that is normal. Use a range GET to verify bytes. The URL must have no query string.

2. **Create the container** — `INSTAGRAM_POST_IG_USER_MEDIA`:

   ```json
   {
     "ig_user_id": "30033512013005479",
     "media_type": "REELS",
     "video_url": "https://files.catbox.moe/xxxxx.mp4",
     "caption": "...plain # hashtags...",
     "share_to_feed": true,
     "thumb_offset": 6300
   }
   ```

   `thumb_offset` is milliseconds: use the end of the wave scan (6.3 s for phone-hears, 11.0 s for voice-wave). Response gives `id` = creation id.

3. **Publish** — `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with `ig_user_id`, `creation_id`, `max_wait_seconds: 300`.
   It polls until FINISHED. A 30 s reel took 22 s; a 20 s reel took 19 s.

4. **Check the caption** — `INSTAGRAM_GET_IG_MEDIA` with the returned media id, fields `id,permalink,caption,media_type,media_product_type,is_shared_to_feed,timestamp`.
   Read the caption text. Hashtags must appear as `#aiengineering`, not `%23aiengineering`.

5. **Report** the permalink, the caption, and that the caption was read back.

## Caption rules

- Write plain `#`. **Never** pass `%23`. The tool description says to encode it, but the API stores `%23` literally and the caption then shows `%23aiengineering`. This happened on the first post of phone-hears (`Dhdc0aQh6Ih` was the fixed repost; the broken one must be edited or deleted by hand in the app).
- 3 hashtags: `#aiengineering #howitworks #latent_arch`.
- Structure: claim sentence, blank line, share task, blank line, hashtags.
- Keep the claim equal to the hook and the share task equal to the CTA line.

Two captions that shipped:

- phone-hears: `Your phone does not hear you. Here is how it knows what you said.` / `Save this. Send it to a friend who talks to their phone all day.` / `#aiengineering #howitworks #latent_arch`
- voice-wave: `Your voice is a wave of air pressure. Your phone measures it 16,000 times a second, turns each slice into a number, and a model turns the numbers into words.` / `That is how your phone hears you.` / `#aiengineering #howitworks #latent_arch`

## What the API cannot do

- **No caption edit.** There is no update-caption tool for Instagram here. A wrong caption means delete-and-repost from the app, or a new post.
- **No delete.** There is no delete-media tool here. Duplicates must be removed by hand in the app.
- **No retry on the same container.** A container that hits `ERROR` is dead. Create a new one.

## Failed publishes seen

| File | Result | Cause |
|------|--------|-------|
| `voice-wave.mp4` via catbox | ERROR twice | Source was H.264 High level 5.0 (`yuvj420p`, full-range). phone-hears is the same level and passed, so level may not be the whole story. |
| `voice-wave-clean.mp4` (re-encoded CRF 20, level 4.0) | Published | Re-encode with `ffmpeg -c:v libx264 -crf 20 -pix_fmt yuv420p -r 24 -c:a aac -b:a 128k -movflags +faststart`. |

Rule: if a container fails with ERROR, try one re-encode (lower level / faststart) and a new container before giving up. Check `ffprobe` and a range GET first. If both reels come from the same mux pipeline, the likelier difference is the file URL host hiccup; retry once with a fresh upload.

## Ready reels (as of this build)

| Reel | Length | Permalink |
|------|--------|-----------|
| phone-hears (retention cut, correct caption) | 30 s | https://www.instagram.com/reel/Dhdc0aQh6Ih/ |
| phone-hears (first post, caption shows `%23...`) | 30 s | https://www.instagram.com/reel/Dhc7HWLqc7N/ — needs manual edit or delete |
| voice-wave | 20 s | https://www.instagram.com/reel/DhddD0xK154/ |
