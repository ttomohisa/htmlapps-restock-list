# Standalone releases / 単一 HTML のリリース

1. Update `app.config.json` and `CHANGELOG.md` in a pull request. Review the build and Cloudflare preview before merging.
2. On a push to `main` that increases the version, [the release workflow](https://github.com/ttomohisa/htmlapps-restock-list/actions/workflows/publish-release.yml) runs the repository checks and packages the readable HTML, self-extracting HTML, ZIP, and SHA-256 checksums. The ZIP includes the manifests, both READMEs and their screenshots, license, and `RELEASE.json` with the exact source commit.
3. The publishing job tags that commit as `v<version>`, uploads all four assets to a draft, verifies the uploaded files, and publishes. PRs never publish; an existing tag for another commit is never moved. If a failed upload leaves a draft, inspect the run and draft before any retry; the workflow will not overwrite either.
4. [GitHub Pages](https://ttomohisa.github.io/htmlapps-restock-list/) deploys separately. Check that its workflow deployed the merge commit, the page reports the expected version, and both downloads in [GitHub Releases](https://github.com/ttomohisa/htmlapps-restock-list/releases) open locally. The release and Pages builds can show different UTC build times.

1. PRで `app.config.json` のバージョンと `CHANGELOG.md` を更新し、マージ前にビルドとCloudflareプレビューを確認します。
2. バージョンが上がったコミットが `main` に入ると、[公開ワークフロー](https://github.com/ttomohisa/htmlapps-restock-list/actions/workflows/publish-release.yml) が検査を行い、通常版HTML、自己展開版HTML、ZIP、SHA-256チェックサムを用意します。ZIPにはマニフェスト、日英READMEとスクリーンショット、ライセンス、対象コミットを記録した `RELEASE.json` が入ります。
3. 対象コミットに `v<version>` タグを作り、4ファイルを下書きに添付して照合後に公開します。PRでは公開せず、別のコミットを指す既存タグは動かしません。失敗して下書きが残った場合は、上書きせず、実行ログと下書きを確認してから再試行してください。
4. [GitHub Pages](https://ttomohisa.github.io/htmlapps-restock-list/) は別のワークフローで公開します。マージコミットのデプロイとページのバージョン、[GitHub Releases](https://github.com/ttomohisa/htmlapps-restock-list/releases) の両HTMLがローカルで開くことを確認します。別々にビルドするため、ビルド日時（UTC）は一致しなくても正常です。
