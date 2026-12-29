require_relative "lib/crawlora/whatnot/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-whatnot"
  spec.version = Crawlora::Whatnot::VERSION
  spec.summary = "Whatnot API client for Crawlora (4 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Whatnot API. Access marketplace categories, live show discovery and details, and public seller profiles. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-whatnot", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-whatnot/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
