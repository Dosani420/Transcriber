const form = document.getElementById("transcribeForm");
const statusBox = document.getElementById("status");
const transcriptSection = document.getElementById("resultSection");
const transcriptText = document.getElementById("transcriptText");
const segmentsSection = document.getElementById("segmentsSection");
const segmentsList = document.getElementById("segmentsList");
const copyBtn = document.getElementById("copyBtn");

const showStatus = (message, type = "info") => {
  statusBox.textContent = message;
  statusBox.classList.remove("d-none", "alert-info", "alert-danger", "alert-success");
  statusBox.classList.add(`alert-${type}`);
};

const hideStatus = () => {
  statusBox.classList.add("d-none");
};

const renderTranscript = (text, segments = []) => {
  transcriptSection.classList.remove("d-none");
  transcriptText.textContent = text || "No transcript text returned.";

  segmentsSection.classList.toggle("d-none", segments.length === 0);
  segmentsList.innerHTML = segments
    .map(
      (segment) => `
        <div class="segment">
          <small>${segment.start?.toFixed?.(2) ?? "?"}s → ${
        segment.end?.toFixed?.(2) ?? "?"
      }s</small>
          <p class="mb-0">${segment.text ?? ""}</p>
        </div>
      `
    )
    .join("");
};

form?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const url = document.getElementById("videoUrl").value.trim();
  const prompt = document.getElementById("prompt").value.trim();

  if (!url) {
    showStatus("Please enter a valid YouTube URL.", "danger");
    return;
  }

  showStatus("Downloading video and preparing audio…");
  transcriptSection.classList.add("d-none");
  segmentsSection.classList.add("d-none");

  try {
    const response = await fetch("/transcribe", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ url, prompt: prompt || undefined }),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Unexpected server error.");
    }

    hideStatus();
    renderTranscript(data.text, data.segments || []);
  } catch (error) {
    console.error(error);
    showStatus(error.message, "danger");
  }
});

copyBtn?.addEventListener("click", async () => {
  const text = transcriptText.textContent;
  if (!text) {
    return;
  }

  try {
    await navigator.clipboard.writeText(text);
    showStatus("Transcript copied to clipboard.", "success");
    setTimeout(hideStatus, 2000);
  } catch {
    showStatus("Unable to copy to clipboard on this browser.", "danger");
  }
});

