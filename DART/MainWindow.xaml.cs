using System;
using System.IO;
using System.Text;
using System.Text.Json;
using System.Windows;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.Wpf;

namespace DART
{
    public partial class MainWindow : Window
    {
        // Shared WebView2 environment used by both the main window and any
        // pop-out diagram windows the HTML asks for via chrome.webview.postMessage.
        private CoreWebView2Environment? _webViewEnv;

        public MainWindow()
        {
            InitializeComponent();
            Loaded += OnLoaded;
        }

        private async void OnLoaded(object sender, RoutedEventArgs e)
        {
            // Clamp the window to the monitor's working area so the title bar
            // is never pushed behind the taskbar (reported by the 442 vWG tester
            // on a 1366x768 laptop: our XAML Height=980 / Width=1480 is bigger
            // than that screen, so CenterScreen left the title bar inaccessible
            // and the whole app undraggable). SystemParameters.WorkArea excludes
            // the taskbar on whichever edge the user has placed it. We use at
            // most 96% of each dimension so the resize chrome shows through.
            var work = SystemParameters.WorkArea;
            var capW = Math.Floor(work.Width * 0.96);
            var capH = Math.Floor(work.Height * 0.96);
            if (Width > capW) Width = capW;
            if (Height > capH) Height = capH;
            // Nudge back inside the work area in case a prior position stuck
            // the window off-screen (multi-monitor unplug, resolution change).
            if (Left < work.Left) Left = work.Left;
            if (Top < work.Top) Top = work.Top;
            if (Left + Width > work.Right) Left = Math.Max(work.Left, work.Right - Width);
            if (Top + Height > work.Bottom) Top = Math.Max(work.Top, work.Bottom - Height);

            try
            {
                var userDataFolder = Path.Combine(
                    Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                    "DART", "WebView2");
                Directory.CreateDirectory(userDataFolder);

                _webViewEnv = await CoreWebView2Environment.CreateAsync(null, userDataFolder);
                await webView.EnsureCoreWebView2Async(_webViewEnv);

                // DevTools stays enabled for the v1.0.1 shakedown. Remove before
                // cutting the release tag -- see BUILD_AND_PUBLISH_DART.md.
                webView.CoreWebView2.Settings.AreDevToolsEnabled = true;
                webView.CoreWebView2.Settings.AreDefaultContextMenusEnabled = true;
                webView.CoreWebView2.Settings.IsStatusBarEnabled = false;

                webView.CoreWebView2.NewWindowRequested += OnNewWindowRequested;
                webView.CoreWebView2.WebMessageReceived += OnWebMessageReceived;

                var resourcesPath = Path.Combine(AppContext.BaseDirectory, "Resources");
                webView.CoreWebView2.SetVirtualHostNameToFolderMapping(
                    "dart.local", resourcesPath, CoreWebView2HostResourceAccessKind.Allow);

                webView.CoreWebView2.Navigate("https://dart.local/index.html");
            }
            catch (Exception ex)
            {
                webView.Visibility = Visibility.Collapsed;
                statusText.Visibility = Visibility.Visible;
                statusText.Text =
                    "DART could not initialise the WebView2 runtime:\n\n" +
                    ex.Message + "\n\n" +
                    "Install the Microsoft Edge WebView2 Runtime (free from Microsoft) and relaunch DART:\n" +
                    "https://developer.microsoft.com/microsoft-edge/webview2/";
            }
        }

        // Only external https:// links come through here now. The ABOUT dialog's
        // links to Discord, GNU, 476 vFG, GitHub releases, etc. open in the
        // user's default web browser via the Windows shell. Anything else is
        // blocked -- the page uses chrome.webview.postMessage for pop-outs
        // instead of window.open, so no non-https request should ever appear
        // here; blocking it defensively keeps file://, javascript:, data: and
        // similar schemes out of surprise new windows.
        private void OnNewWindowRequested(object? sender, CoreWebView2NewWindowRequestedEventArgs args)
        {
            args.Handled = true;
            if (!string.IsNullOrEmpty(args.Uri) &&
                args.Uri.StartsWith("https://", StringComparison.OrdinalIgnoreCase))
            {
                try
                {
                    System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo
                    {
                        FileName = args.Uri,
                        UseShellExecute = true
                    });
                }
                catch
                {
                    // best effort -- don't crash DART if link opening fails
                }
            }
        }

        // Pop-out diagrams. popoutDiagram() in index.html serialises the SVG
        // to a self-contained HTML document and sends it here as a webMessage.
        // We open a new WPF window hosting its own WebView2, navigate it to a
        // data:text/html URL, and show it. No NewWindowRequested round-trip,
        // no document.write across windows, no async deferrals in UI threads.
        private async void OnWebMessageReceived(object? sender, CoreWebView2WebMessageReceivedEventArgs args)
        {
            if (_webViewEnv == null) return;
            string json;
            try { json = args.WebMessageAsJson; }
            catch { return; }

            string cmd, title, html;
            int width, height;
            try
            {
                using var doc = JsonDocument.Parse(json);
                var root = doc.RootElement;
                if (root.ValueKind != JsonValueKind.Object) return;
                cmd = root.TryGetProperty("cmd", out var c) && c.ValueKind == JsonValueKind.String
                        ? (c.GetString() ?? "") : "";
                if (cmd != "popout") return;
                title = root.TryGetProperty("title", out var t) && t.ValueKind == JsonValueKind.String
                        ? (t.GetString() ?? "DART Diagram") : "DART Diagram";
                html = root.TryGetProperty("html", out var h) && h.ValueKind == JsonValueKind.String
                        ? (h.GetString() ?? "") : "";
                width = root.TryGetProperty("w", out var w) && w.ValueKind == JsonValueKind.Number
                        ? w.GetInt32() : 1200;
                height = root.TryGetProperty("h", out var hp) && hp.ValueKind == JsonValueKind.Number
                        ? hp.GetInt32() : 800;
            }
            catch
            {
                return;
            }
            if (string.IsNullOrEmpty(html)) return;

            try
            {
                var popupWindow = new Window
                {
                    Title = title,
                    Width = Math.Max(400, width),
                    Height = Math.Max(300, height),
                    Owner = this,
                    Icon = this.Icon,
                    WindowStartupLocation = WindowStartupLocation.CenterOwner
                };
                var popView = new WebView2();
                popupWindow.Content = popView;
                popupWindow.Show();

                await popView.EnsureCoreWebView2Async(_webViewEnv);
                popView.CoreWebView2.Settings.AreDefaultContextMenusEnabled = true;
                popView.CoreWebView2.Settings.AreDevToolsEnabled = true;
                // Any https:// link clicked inside the pop-out window also
                // routes to the system default browser via the main handler.
                popView.CoreWebView2.NewWindowRequested += OnNewWindowRequested;

                // base64-encoded data URL so the HTML (which contains the full
                // SVG markup, quotes and all) does not need URL-escaping and
                // the 2 MB Navigate() URL cap stays comfortable even for the
                // large SIDE PROFILE diagram.
                var b64 = Convert.ToBase64String(Encoding.UTF8.GetBytes(html));
                popView.CoreWebView2.Navigate("data:text/html;charset=utf-8;base64," + b64);
            }
            catch
            {
                // Don't crash DART if the popup setup fails.
            }
        }
    }
}
