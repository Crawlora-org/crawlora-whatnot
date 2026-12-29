use crawlora_whatnot::{Client, ModelWhatnotCategoriesResponseDoc, WhatnotCategoriesParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.whatnot.categories(Default::default()).await?;
    let data: ModelWhatnotCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
