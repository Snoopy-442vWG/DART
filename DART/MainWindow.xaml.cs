using System;
using System.IO;
using System.Windows;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.Wpf;

namespace DART
{
    public partial class MainWindow : Window
    {
        // Shared WebView2 environment used by both the main window and any
        // pop-out diagram windows that the HTML's popoutDiagram() opens via
        // window.open(). Capturing it as a field (instead of a local var in
        // OnLoaded) lets OnNewWindowRequested wire pop-out WebView2s to the
        // same WebView2 user-data folder.
        private CoreWebView2Environment? _webViewEnv;

        public MainWindow()
        {
            InitializeComponent();
            Loaded += OnLoaded;
        }

        private async void OnLoaded(object sender, RoutedEventArgs e)
        {
            try
            {
                var userDataFolder = Path.Combine(
                    Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                    "DART", "WebView2");
                Directory.CreateDirectory(userDataFolder);

                _webViewEnv = await CoreWebView2Environment.CreateAsync(null, userDataFolder);
                await webView.EnsureCoreWebView2Async(_webViewEnv);

                // DevTools temporarily enabled for the v1.0.1 diagnostic build so
                // the user can hit F12 and see any JS error that is breaking the UI.
                webView.CoreWebView2.Settings.AreDevToolsEnabled = true;
                webView.CoreWebView2.Settings.AreDefaultContextMenusEnabled = true;
                webView.CoreWebView2.Settings.IsStatusBarEnabled = false;

                webView.CoreWebView2.NewWindowRequested += OnNewWindowRequested;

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

        // Two paths for new-window requests from DART's HTML:
        //
        // 1. https:// URLs (ABOUT dialog links to Discord / gnu.org / 476 vFG /
        //    the GitHub release page, "Update available" badge, etc.) open in
        //    the user's default web browser via the Windows shell. Restricted
        //    to https:// so a hostile page couldn't push file://, javascript:,
        //    etc. at us.
        //
        // 2. Everything else (about:blank from the Pop-out buttons on the
        //    diagram cards -- popoutDiagram() in index.html calls
        //    window.open('about:blank', ...) then writes the diagram HTML into
        //    the new window via document.write) opens in a NEW WPF window with
        //    its own WebView2 so the write succeeds.
        private async void OnNewWindowRequested(object? sender, CoreWebView2NewWindowRequestedEventArgs args)
        {
            if (!string.IsNullOrEmpty(args.Uri) &&
                args.Uri.StartsWith("https://", StringComparison.OrdinalIgnoreCase))
            {
                args.Handled = true;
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
                return;
            }

            // Internal popup (about:blank, blob:, etc.) -> open in a new WPF
            // window hosting its own WebView2. popoutDiagram() in index.html
            // writes its HTML content into the returned window after
            // window.open() returns, so we need to supply a real WebView2 via
            // args.NewWindow before the Deferral completes.
            if (_webViewEnv == null) return;
            args.Handled = true;
            var deferral = args.GetDeferral();
            try
            {
                int width = 1200, height = 800;
                if (args.WindowFeatures != null && args.WindowFeatures.HasSize)
                {
                    width = (int)args.WindowFeatures.Width;
                    height = (int)args.WindowFeatures.Height;
                }

                var popupWindow = new Window
                {
                    Title = "DART Diagram",
                    Width = width,
                    Height = height,
                    Owner = this,
                    Icon = this.Icon,
                    WindowStartupLocation = WindowStartupLocation.CenterOwner
                };
                var popView = new WebView2();
                popupWindow.Content = popView;
                await popView.EnsureCoreWebView2Async(_webViewEnv);

                // Any https:// link clicked inside the pop-out window also
                // routes to the system default browser via the same handler.
                popView.CoreWebView2.NewWindowRequested += OnNewWindowRequested;

                args.NewWindow = popView.CoreWebView2;
                popupWindow.Show();
            }
            catch
            {
                // Don't crash DART if the popup setup fails; the user will
                // just see nothing happen when they click Pop-out.
            }
            finally
            {
                deferral.Complete();
            }
        }
    }
}
