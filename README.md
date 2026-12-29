# subnet-docs

This repository serves as a knowledge base for all subnet information within the Bittensor ecosystem. It provides structured documentation for each subnet to help users, developers, and stakeholders understand their purpose, technical specifications, and operational details. This is also currently in use by [Backprop Finance](https://backprop.finance/) by Tensorplex Labs.

## How to Add Your Subnet Information

Thank you for your interest in adding your subnet to our repository! Follow these steps to ensure your subnet information is properly included:

### 1. Folder Structure

Create a new folder in the repository under the `data` directory using your subnet's netuid as the folder name:

> [!NOTE]
> We recommend using Subnet 52 (Tensorplex Dojo) as a template to start from.

```
subnet-docs/
├── data/
│   ├── 1/                  # Subnet netuid
│   │   ├── subnet.json     # Required
│   │   └── description.html  # Optional
│   ├── <YOUR_NETUID>/      # Your subnet's netuid
│   │   ├── subnet.json     # Required
│   │   └── description.html  # Optional
```

### 2. Required Documentation

#### subnet.json (Mandatory)

Your subnet folder must contain a `subnet.json` file that follows the schema format. Here's an example template:

```jsonc
{
  "$schema": "../../schema.json",
  "bittensor_id": "your_identifier",
  "name": "Your Subnet Name",
  "github": ["https://github.com/your-org/your-repo"],
  "hw_requirements": "https://github.com/your-org/your-repo/hardware-specs.md",
  "image_url": "https://example.com/your-subnet-logo.png", // For more details, please refer to the following section about how to upload token images
  "description": "description.html", // Reference to optional HTML file. If description.html is not provided, please leave this field empty.
  "bittensor_discord_id": "discord_channel_id",
  "team": "Your Team Name",
  "summary": "Brief summary of your subnet's purpose and functionality.",
  "categories": ["Category1", "Category2"], // Defined in categories.json. Please refer to the following section about how to add a new category.
  "websites": [
    {
      "label": "twitter", // All supported labels: substack, tao.bot, whitepaper, miner dashboard, huggingface, website, twitter, roadmap, wandb logger, market analysis, blog, chrome extension, discord, omega focus, dashboard, leaderboard, application.
      "url": "https://x.com/YourHandle"
    },
    {
      "label": "website",
      "url": "https://www.yourwebsite.com"
    },
    {
      "label": "dashboard",
      "url": "https://www.yourwebsite.com/dashboard"
    }
  ]
}
```

### 3. Images and Additional Resources

- We will host your subnet logo at a stable URL (referenced in the `image_url` field), therefore please provide a downloadable link for the image in the PR and we will host it for you. The image should have a minimum resolution of 128x128. The following formats are supported: SVG, PNG, JPG, WEBP.
- description.html is optional. You may provide a more detailed description with HTML formatting in a `description.html` file. If not provided, please leave this field empty.
- To add a new category that is not already defined in `categories.json`, please include justification in the PR.
- The label `tplx_publication_link` is reserved for Tensorplex Labs publications, which will be managed by the team instead.

<!--
#### Internal note: Uploading images

Simply upload the image satisyfing the conditions above to the S3 bucket at the following path:
`assets/subnet-logos/{netuid}/v{id}.{format}`
-->

### 4. Profile Page Content (Optional)

The Backprop subnet profile page can show what your subnet does, who takes part, what it costs to use and common questions. Add them to `subnet.json` under `profile`:

```jsonc
"profile": {
  "label": "AI inference",
  "about": "Example runs a decentralized inference network. Miners serve model requests and validators score their quality and speed.",
  "roles": [
    { "name": "Miner", "description": "Serves inference requests." },
    { "name": "Validator", "description": "Scores response quality and availability." }
  ],
  "useCases": [
    { "title": "Application inference", "description": "Run model requests for apps." }
  ],
  "pricing": {
    "model": "usage_based", // free, usage_based, subscription, contact_sales or not_offered
    "currency": "USD",
    "plans": [
      { "name": "Pay as you go", "amount": 1, "billingUnit": "1000 requests", "features": ["API access"] }
    ],
    "cta": { "label": "View pricing", "url": "https://example.com/pricing" },
    "costExplanation": "Service pricing only. Registration burn is separate."
  },
  "faq": [
    { "question": "Who runs the network?", "answer": "Miners serve requests and validators score them." }
  ],
  "sources": ["https://example.com", "https://github.com/your-org/your-repo"], // required: where the content comes from
  "updatedAt": "2026-12-21" // required: date of this content, YYYY-MM-DD
}
```

- Every section is optional. Leave out a section you have no information for: the page shows it as unavailable rather than guessing.
- `label` is the short category on the profile hero, e.g. "AI inference". Leave it out if your first entry in `categories` already says it: the page then shows that category.
- `about` is the plain-text intro of the profile page's About section: what the subnet does, who uses it and how it works, in 2-4 sentences (at most 1200 characters). The profile page uses it instead of `description.html`.
- Write from your own website, docs or team. List those pages in `sources` so reviewers can check them.
- `pricing` is the price of your product or service, not the alpha token price and not the registration burn.
- Pricing must agree with itself: `not_offered` has no plans, `free` plans cost 0 (or no amount), and a plan with an `amount` above 0 needs a `currency`.
- All text is shown as plain text: HTML and Markdown are not rendered.
- `updatedAt` is a real date, at most one day ahead of today (UTC).
- Limits: 10 roles, 10 use cases, 10 plans, 20 FAQ entries; URLs must be `https://`. `schema.json` has the full rules, and CI rejects a profile that breaks them (`python validate_profiles.py`, needs `pip install jsonschema`).
- Do not edit `subnets.json` by hand: it is generated from `data/` when your PR is merged, and CI refuses a PR whose `subnets.json` differs from the generator's output.

## Contribution Process

1. Fork this repository
2. Create a new branch for your subnet documentation
3. Add your subnet folder with the required `subnet.json` and optional `description.html` files
4. Submit a pull request with a clear description of your subnet
5. Once approved, your subnet documentation will be merged and published

## Additional Info: How the Documentation is Generated

The `generate_subnets.py` script processes all subnet folders and generates consolidated documentation:

- It scans all directories in the `data/` folder
- Processes each subnet's `subnet.json` file and incorporates the `description.html` content when available
- Checks that every category is listed in `categories.json`
- `validate_profiles.py` checks each `profile` block against `schema.json` (on every PR and push)
- Generates standardized output files with consistent formatting for downstream use (e.g. Subnet Info page on Backprop Finance)

> [!NOTE]
> The script automatically runs when changes are merged to the main branch, so you don't need to run it manually.

## Questions or Issues?

If you have any questions about adding your subnet documentation, please open an issue in this repository or reach out to us.

Thank you for contributing to our repository!
